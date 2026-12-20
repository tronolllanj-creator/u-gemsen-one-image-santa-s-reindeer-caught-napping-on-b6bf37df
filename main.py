#!/usr/bin/env python3
import os
import sys

def main():
    # Locate bundled reindeer.jpg next to this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    asset_path = os.path.join(script_dir, "reindeer.jpg")
    
    # Read bytes from the asset
    with open(asset_path, "rb") as f:
        data = f.read()
        
    # Validate JPEG magic bytes (FF D8) and size <= 1048576 bytes
    if not data.startswith(b"\xff\xd8") or len(data) > 1048576:
        raise ValueError("Invalid JPEG or file size exceeds 1MB")
        
    # Determine output directory from MAKEFUN_OUTPUT_DIR or default /output
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    # Write bytes verbatim to entry.png inside the output directory
    out_path = f"{out_dir}{os.sep}entry.png"
    with open(out_path, "wb") as f:
        f.write(data)
        
    # Best-effort also write to /output/entry.png if out_dir is different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.png", "wb") as f:
                f.write(data)
        except Exception:
            pass
            
    # Print output path and byte count
    print(f"{out_path} {len(data)}")

if __name__ == "__main__":
    main()
