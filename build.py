"""Generate *_pb2.py modules from src/volue/mesh/proto/**.proto."""

import sys
from importlib import resources
from pathlib import Path

from grpc_tools import protoc

# Root for proto imports, e.g.: `import "volue/mesh/proto/type/resources.proto"`.
SRC_DIR = Path(__file__).parent / "src"
PROTO_DIR = SRC_DIR / "volue/mesh/proto"


def build_package_protos() -> None:
    # Directory with the well-known protos, e.g.: google/protobuf/*.proto.
    well_known_protos_include = resources.files("grpc_tools") / "_proto"

    proto_files = sorted(PROTO_DIR.rglob("*.proto"))
    if not proto_files:
        sys.exit(f"error: no .proto files found in '{PROTO_DIR}'")

    for proto_file in proto_files:
        command = [
            "grpc_tools.protoc",
            f"--proto_path={SRC_DIR}",
            f"--proto_path={well_known_protos_include}",
            f"--python_out={SRC_DIR}",
            f"--pyi_out={SRC_DIR}",
            f"--grpc_python_out={SRC_DIR}",
            str(proto_file),
        ]
        if protoc.main(command) != 0:
            sys.exit(f"error: {command} failed")


if __name__ == "__main__":
    build_package_protos()
