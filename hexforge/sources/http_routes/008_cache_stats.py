# HexForge AI — extracted Flask route handler source
# Route: GET /api/cache/stats
# Handler: cache_stats
# Source lines: 9273-9276 in hexforge/server.py
# Reference extract; active runtime implementation is hexforge/server.py.

@app.route("/api/cache/stats", methods=["GET"])
def cache_stats():
    """Get cache statistics"""
    return jsonify(cache.get_stats())
