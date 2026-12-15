# HexForge AI — extracted Flask route handler source
# Route: POST /api/cache/clear
# Handler: clear_cache
# Source lines: 9278-9284 in hexforge/server.py
# Reference extract; active runtime implementation is hexforge/server.py.

@app.route("/api/cache/clear", methods=["POST"])
def clear_cache():
    """Clear the cache"""
    cache.cache.clear()
    cache.stats = {"hits": 0, "misses": 0, "evictions": 0}
    logger.info("🧹 Cache cleared")
    return jsonify({"success": True, "message": "Cache cleared"})
