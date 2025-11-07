"""
Flask Web Application for Cloud Security Configuration Audit
Provides a user-friendly web interface
"""

from flask import Flask, render_template, request, jsonify, send_file, session
import os
import json
from pathlib import Path
from werkzeug.utils import secure_filename
from datetime import datetime
import tempfile
import shutil

from config_parser import ConfigParser
from audit_engine import SecurityAuditEngine
from report_generator import ReportGenerator

# Try to import AI agent (optional)
try:
    from ai_agent import AIAgent
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False

app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config['UPLOAD_FOLDER'] = tempfile.mkdtemp()
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'json', 'yaml', 'yml'}

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.route('/')
def index():
    """Main page"""
    return render_template('index.html', ai_available=AI_AVAILABLE)


@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and perform audit"""
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Please upload JSON or YAML files.'}), 400
        
        # Get options from form
        standard = request.form.get('standard', 'aws_cis')
        use_ai = request.form.get('use_ai', 'false').lower() == 'true'
        ai_provider = request.form.get('ai_provider', 'openai')
        ai_model = request.form.get('ai_model', '')
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Parse configuration
        config_parser = ConfigParser()
        config_data = config_parser.parse(Path(filepath))
        
        # Initialize AI Agent if requested
        ai_agent = None
        if use_ai and AI_AVAILABLE:
            try:
                ai_agent = AIAgent(
                    provider=ai_provider,
                    model=ai_model if ai_model else None
                )
            except Exception as e:
                # Continue without AI if initialization fails
                use_ai = False
        
        # Perform security audit
        audit_engine = SecurityAuditEngine(standard=standard)
        audit_results = audit_engine.audit(config_data, filename)
        
        # AI-powered enhancements
        if ai_agent:
            try:
                audit_results['findings'] = ai_agent.enhance_recommendations(
                    audit_results['findings'],
                    config_data
                )
                ai_summary = ai_agent.generate_executive_summary(audit_results)
                audit_results['ai_executive_summary'] = ai_summary
                ai_analysis = ai_agent.analyze_configuration(config_data, filename)
                audit_results['ai_analysis'] = ai_analysis
            except Exception as e:
                # Continue without AI enhancements if they fail
                pass
        
        # Generate PDF report
        report_generator = ReportGenerator()
        pdf_filename = f"audit_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], pdf_filename)
        
        try:
            report_generator.generate_pdf_report(audit_results, pdf_path)
            pdf_generated = True
        except Exception as e:
            pdf_generated = False
            pdf_filename = None
        
        # Store PDF path in session for download
        if pdf_generated:
            session['pdf_path'] = pdf_path
            session['pdf_filename'] = pdf_filename
        
        # Prepare response
        response_data = {
            'success': True,
            'config_file': filename,
            'audit_results': audit_results,
            'pdf_generated': pdf_generated,
            'pdf_filename': pdf_filename,
            'pdf_download_url': f'/download/{pdf_filename}' if pdf_generated else None,
            'ai_used': use_ai and ai_agent is not None
        }
        
        return jsonify(response_data)
    
    except Exception as e:
        return jsonify({'error': f'Error processing file: {str(e)}'}), 500


@app.route('/download/<filename>')
def download_file(filename):
    """Download generated PDF report"""
    try:
        # Try to get from session first
        pdf_path = session.get('pdf_path')
        
        # If not in session, try to find in upload folder
        if not pdf_path or not os.path.exists(pdf_path):
            pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        if os.path.exists(pdf_path):
            return send_file(
                pdf_path,
                as_attachment=True,
                download_name=filename,
                mimetype='application/pdf'
            )
        else:
            return jsonify({'error': 'PDF file not found. Please run the audit again.'}), 404
    except Exception as e:
        return jsonify({'error': f'Error downloading file: {str(e)}'}), 500


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'ai_available': AI_AVAILABLE
    })


if __name__ == '__main__':
    print("="*60)
    print("Cloud Security Configuration Audit - Web Interface")
    print("="*60)
    print(f"AI Agent Available: {AI_AVAILABLE}")
    if AI_AVAILABLE:
        print("To use AI features, set OPENAI_API_KEY or ANTHROPIC_API_KEY")
    print("="*60)
    print("\nStarting web server...")
    print("Open your browser and navigate to: http://127.0.0.1:5000")
    print("\nPress CTRL+C to stop the server")
    print("="*60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)

