# HexForge AI — extracted Flask route handler source
# Route: GET /api/error-handling/statistics
# Handler: get_error_statistics
# Source lines: 17049-17061 in hexforge/server.py
# Reference extract; active runtime implementation is hexforge/server.py.

@app.route("/api/error-handling/statistics", methods=["GET"])
def get_error_statistics():
    """Get error handling statistics"""
    try:
        stats = error_handler.get_error_statistics()
        return jsonify({
            "success": True,
            "statistics": stats,
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        logger.error(f"Error getting error statistics: {str(e)}")
        return jsonify({"error": f"Server error: {str(e)}"}), 500
