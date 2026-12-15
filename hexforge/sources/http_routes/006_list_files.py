# HexForge AI — extracted Flask route handler source
# Route: GET /api/files/list
# Handler: list_files
# Source lines: 9219-9228 in hexforge/server.py
# Reference extract; active runtime implementation is hexforge/server.py.

@app.route("/api/files/list", methods=["GET"])
def list_files():
    """List files in a directory"""
    try:
        directory = request.args.get("directory", ".")
        result = file_manager.list_files(directory)
        return jsonify(result)
    except Exception as e:
        logger.error(f"💥 Error listing files: {str(e)}")
        return jsonify({"error": f"Server error: {str(e)}"}), 500
