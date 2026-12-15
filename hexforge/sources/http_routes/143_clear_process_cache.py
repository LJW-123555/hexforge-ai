# HexForge AI — extracted Flask route handler source
# Route: POST /api/process/clear-cache
# Handler: clear_process_cache
# Source lines: 16781-16796 in hexforge/server.py
# Reference extract; active runtime implementation is hexforge/server.py.

@app.route("/api/process/clear-cache", methods=["POST"])
def clear_process_cache():
    """Clear the advanced cache"""
    try:
        enhanced_process_manager.cache.clear()

        logger.info("🧹 Process cache cleared")
        return jsonify({
            "success": True,
            "message": "Cache cleared successfully",
            "timestamp": datetime.now().isoformat()
        })

    except Exception as e:
        logger.error(f"💥 Error clearing cache: {str(e)}")
        return jsonify({"error": f"Server error: {str(e)}"}), 500
