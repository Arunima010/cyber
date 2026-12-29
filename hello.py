import os
print("hello from the cluster")
out = os.environ.get("ASTRAQ_OUTPUT", ".")
open(os.path.join(out, "result.txt"), "w").write("saved\n")
