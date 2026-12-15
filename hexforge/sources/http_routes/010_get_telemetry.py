# HexForge AI — extracted Flask route handler source
# Route: GET /api/telemetry
# Handler: get_telemetry
# Source lines: 9287-9290 in hexforge/server.py
# Reference extract; active runtime implementation is hexforge/server.py.

@app.route("/api/telemetry", methods=["GET"])
def get_telemetry():
    """Get system telemetry"""
    return jsonify(telemetry.get_stats())
