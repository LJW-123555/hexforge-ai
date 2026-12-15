# HexForge AI — extracted Flask route handler source
# Route: DELETE /api/files/delete
# Handler: delete_file
# Source lines: 9203-9217 in hexforge/server.py
# Reference extract; active runtime implementation is hexforge/server.py.

@app.route("/api/files/delete", methods=["DELETE"])
def delete_file():
    """Delete a file or directory"""
    try:
        params = request.json
        filename = params.get("filename", "")

        if not filename:
            return jsonify({"error": "Filename is required"}), 400

        result = file_manager.delete_file(filename)
        return jsonify(result)
    except Exception as e:
        logger.error(f"💥 Error deleting file: {str(e)}")
        return jsonify({"error": f"Server error: {str(e)}"}), 500
