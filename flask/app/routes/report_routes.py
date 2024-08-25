from flask import Blueprint, request, jsonify
from app.services.ReportsService import ReportsService

report_bp = Blueprint('reports', __name__)

@report_bp.route('/api/reports/process', methods=['POST'])
def processReport():
    data = request.json
    try:
        processing_cost = ReportsService.process(data['report_id'])
        return jsonify({'successful': True, 'processingCost': processing_cost})
    except Exception as e:
        print(f"Report processing failed for Report[{data['report_id']}]: ", str(e))
        return jsonify({'successful': False, 'errorMessage': str(e)})