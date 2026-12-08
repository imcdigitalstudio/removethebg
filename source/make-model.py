#!/usr/bin/env python3
"""Builds the v3 cutout model from the public U2-Net-p (Apache-2.0) during the Netlify build.
Usage: python3 source/make-model.py <u2netp.onnx> <out.onnx>
Same weights, three changes:
  1. any input size (the site keeps each photo's shape instead of squashing it to 320x320),
  2. only the main mask output (the 6 side outputs are never used),
  3. weights stored as 16-bit floats (4.6 MB -> 2.4 MB download, same results).
"""
import sys
import numpy as np
import onnx
from onnx import helper, numpy_helper, TensorProto, utils

src, out = sys.argv[1], sys.argv[2]
m = onnx.load(src)

# 1) dynamic height and width
for vi in list(m.graph.input) + list(m.graph.output):
    d = vi.type.tensor_type.shape.dim
    d[2].dim_param = "H"
    d[3].dim_param = "W"
onnx.save(m, out)

# 2) keep only the main output
utils.extract_model(out, out, [m.graph.input[0].name], [m.graph.output[0].name])
m = onnx.load(out)

# 3) 16-bit weights, cast back to 32-bit at load time
g = m.graph
inits = {i.name: i for i in g.initializer}
casts = []
for n in g.node:
    if n.op_type != "Conv":
        continue
    for name in n.input[1:]:
        if name not in inits:
            continue
        t = inits.pop(name)
        g.initializer.remove(t)
        g.initializer.append(numpy_helper.from_array(numpy_helper.to_array(t).astype(np.float16), name + "_h"))
        casts.append(helper.make_node("Cast", [name + "_h"], [name], to=TensorProto.FLOAT))
nodes = list(g.node)
del g.node[:]
g.node.extend(casts + nodes)
m.producer_name = "removethebg"
onnx.checker.check_model(m)
onnx.save(m, out)
print(f"made {out}: {len(casts)} weight tensors in 16-bit")
