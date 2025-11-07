// Form handling
document.addEventListener('DOMContentLoaded', function() {
    const uploadForm = document.getElementById('uploadForm');
    const useAiCheckbox = document.getElementById('use_ai');
    const aiOptions = document.getElementById('aiOptions');
    const submitBtn = document.getElementById('submitBtn');
    const resultsSection = document.getElementById('resultsSection');
    const errorSection = document.getElementById('errorSection');
    const resultsContent = document.getElementById('resultsContent');
    const downloadBtn = document.getElementById('downloadBtn');
    const downloadBtnBottom = document.getElementById('downloadBtnBottom');
    const downloadBtnBottomBtn = document.getElementById('downloadBtnBottomBtn');
    
    let pdfFilename = null;
    let pdfDownloadUrl = null;

    // Toggle AI options
    if (useAiCheckbox) {
        useAiCheckbox.addEventListener('change', function() {
            if (this.checked) {
                aiOptions.style.display = 'block';
            } else {
                aiOptions.style.display = 'none';
            }
        });
    }

    // Handle form submission
    uploadForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        // Hide previous results/errors
        resultsSection.style.display = 'none';
        errorSection.style.display = 'none';
        
        // Show loading state
        submitBtn.disabled = true;
        submitBtn.querySelector('.btn-text').style.display = 'none';
        submitBtn.querySelector('.btn-loader').style.display = 'inline';
        
        const formData = new FormData(uploadForm);
        
        try {
            const response = await fetch('/upload', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            
            if (response.ok && data.success) {
                // Store PDF filename and download URL
                pdfFilename = data.pdf_filename;
                
                // Display results
                displayResults(data);
                
                // Show download button if PDF was generated
                if (data.pdf_generated && pdfFilename) {
                    pdfDownloadUrl = data.pdf_download_url || `/download/${pdfFilename}`;
                    
                    // Show top download button
                    downloadBtn.style.display = 'inline-block';
                    downloadBtn.onclick = function() {
                        window.location.href = pdfDownloadUrl;
                    };
                    
                    // Show bottom download button
                    downloadBtnBottom.style.display = 'block';
                    downloadBtnBottomBtn.onclick = function() {
                        window.location.href = pdfDownloadUrl;
                    };
                } else {
                    downloadBtn.style.display = 'none';
                    downloadBtnBottom.style.display = 'none';
                }
            } else {
                // Display error
                showError(data.error || 'An error occurred while processing the file.');
            }
        } catch (error) {
            showError('Network error: ' + error.message);
        } finally {
            // Reset button state
            submitBtn.disabled = false;
            submitBtn.querySelector('.btn-text').style.display = 'inline';
            submitBtn.querySelector('.btn-loader').style.display = 'none';
        }
    });

    // Download PDF button - handler is set dynamically after audit completes

    function displayResults(data) {
        const results = data.audit_results;
        const summary = results.summary;
        const complianceScore = results.compliance_score;
        
        // Determine score class
        let scoreClass = 'score-poor';
        if (complianceScore >= 90) scoreClass = 'score-excellent';
        else if (complianceScore >= 70) scoreClass = 'score-good';
        else if (complianceScore >= 50) scoreClass = 'score-fair';
        
        let html = `
            <div class="summary-box">
                <h3>Executive Summary</h3>
                ${data.ai_used && results.ai_executive_summary ? `
                    <div class="ai-summary">
                        <h3>🤖 AI-Generated Analysis</h3>
                        <p>${results.ai_executive_summary.replace(/\n/g, '<br>')}</p>
                    </div>
                ` : ''}
                <div class="compliance-score ${scoreClass}">
                    ${complianceScore.toFixed(1)}%
                </div>
                <div class="summary-stats">
                    <div class="stat-item">
                        <span class="stat-value">${results.total_checks}</span>
                        <span class="stat-label">Total Checks</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value" style="color: #f44336;">${summary.CRITICAL}</span>
                        <span class="stat-label">Critical</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value" style="color: #ff9800;">${summary.HIGH}</span>
                        <span class="stat-label">High</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value" style="color: #2196f3;">${summary.MEDIUM}</span>
                        <span class="stat-label">Medium</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value" style="color: #4caf50;">${summary.LOW}</span>
                        <span class="stat-label">Low</span>
                    </div>
                </div>
            </div>
        `;
        
        // Group findings by severity
        const findingsBySeverity = {
            CRITICAL: [],
            HIGH: [],
            MEDIUM: [],
            LOW: []
        };
        
        results.findings.forEach(finding => {
            if (findingsBySeverity[finding.severity]) {
                findingsBySeverity[finding.severity].push(finding);
            }
        });
        
        // Display findings by severity
        html += '<div class="findings-section">';
        
        const severityOrder = ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW'];
        const severityClasses = {
            CRITICAL: 'severity-critical',
            HIGH: 'severity-high',
            MEDIUM: 'severity-medium',
            LOW: 'severity-low'
        };
        
        severityOrder.forEach(severity => {
            const findings = findingsBySeverity[severity];
            if (findings.length > 0) {
                html += `
                    <div class="severity-section">
                        <div class="severity-header ${severityClasses[severity]}">
                            ${severity} Severity Findings (${findings.length})
                        </div>
                `;
                
                findings.forEach((finding, index) => {
                    const remediation = finding.ai_enhanced_remediation || finding.remediation || 'No remediation provided';
                    html += `
                        <div class="finding-item">
                            <h4>
                                [${index + 1}] ${finding.rule_id}: ${finding.rule_name}
                                ${finding.ai_enhanced_remediation ? '<span class="ai-badge">AI-Enhanced</span>' : ''}
                            </h4>
                            <div class="finding-detail">
                                <strong>Standard:</strong> ${finding.standard}
                            </div>
                            <div class="finding-detail">
                                <strong>Category:</strong> ${finding.category}
                            </div>
                            <div class="finding-detail">
                                <strong>Resource:</strong> ${finding.resource}
                            </div>
                            <div class="finding-detail">
                                <strong>Status:</strong> ${finding.status}
                            </div>
                            <div class="finding-detail">
                                <strong>Description:</strong> ${finding.description}
                            </div>
                            <div class="finding-detail">
                                <strong>Remediation:</strong> 
                                <div style="margin-top: 8px; padding-left: 10px; border-left: 3px solid #667eea;">
                                    ${remediation.replace(/\n/g, '<br>')}
                                </div>
                            </div>
                        </div>
                    `;
                });
                
                html += '</div>';
            }
        });
        
        if (results.findings.length === 0) {
            html += `
                <div class="finding-item" style="border-left-color: #4caf50;">
                    <h4>✓ No Security Issues Found</h4>
                    <p>Your configuration is compliant with the selected security standards!</p>
                </div>
            `;
        }
        
        html += '</div>';
        
        resultsContent.innerHTML = html;
        resultsSection.style.display = 'block';
        
        // Scroll to results
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    
    function showError(message) {
        document.getElementById('errorMessage').textContent = message;
        errorSection.style.display = 'block';
        errorSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
});

