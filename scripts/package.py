"""Compatibility shim: create all three versioned platform distributions."""
import json
from package_platforms import build_all
if __name__=='__main__': print(json.dumps(build_all(),indent=2))
