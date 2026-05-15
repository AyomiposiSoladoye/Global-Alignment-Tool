/* Global Sequence Alignment Tool - Phase D JavaScript */

function switchTab(tabName) {
    // Hide all tab contents
    const tabContents = document.querySelectorAll('.tab-content');
    tabContents.forEach(tab => tab.classList.remove('active'));
    
    // Deactivate all tab buttons
    const tabButtons = document.querySelectorAll('.tab-button');
    tabButtons.forEach(btn => btn.classList.remove('active'));
    
    // Activate selected tab
    const selectedTab = document.getElementById(tabName);
    if (selectedTab) {
        selectedTab.classList.add('active');
    }
    
    // Activate selected button
    event.target.classList.add('active');
}

function showLoading() {
    document.getElementById('loadingModal').classList.add('show');
}

function hideLoading() {
    document.getElementById('loadingModal').classList.remove('show');
}

function performAlignment() {
    const username = document.getElementById('username').value.trim();
    const seq1 = document.getElementById('seq1').value.trim();
    const seq2 = document.getElementById('seq2').value.trim();
    const seq_type = document.getElementById('seq_type').value;
    const preset = document.getElementById('preset').value;
    
    if (!username) {
        alert('Please enter a username');
        return;
    }
    
    if (!seq1 || !seq2) {
        alert('Please enter both sequences');
        return;
    }
    
    showLoading();
    
    fetch('/api/align', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            username: username,
            seq1: seq1,
            seq2: seq2,
            seq_type: seq_type,
            preset: preset
        })
    })
    .then(response => response.json())
    .then(data => {
        hideLoading();
        
        if (data.success) {
            displayResults(data);
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(error => {
        hideLoading();
        alert('Network error: ' + error);
    });
}

function displayResults(data) {
    let output = `ALIGNMENT RESULTS
==============================================================

Sequence Type: ${data.seq_type}
Scoring Preset: ${data.preset_name}

Scoring Parameters:
  Match: ${data.match_score}
  Mismatch: ${data.mismatch_penalty}
  Gap: ${data.gap_penalty}

Score Matrix (first 10x10):
--------------------------------------------------------------
`;
    
    // Format matrix
    const matrix = data.matrix;
    for (let i = 0; i < Math.min(10, matrix.length); i++) {
        let row = '';
        for (let j = 0; j < Math.min(10, matrix[i].length); j++) {
            row += String(matrix[i][j]).padStart(7);
        }
        output += row + '\n';
    }
    
    output += `
--------------------------------------------------------------

ALIGNED SEQUENCES:
--------------------------------------------------------------

Seq1: ${data.aligned_seq1}
      ${data.alignment_string}
Seq2: ${data.aligned_seq2}

Alignment Score: ${data.score}

Legend: | = match, : = mismatch, space = gap

--------------------------------------------------------------
[OK] Result saved to database
`;
    
    document.getElementById('results').textContent = output;
}

function clearInputs() {
    document.getElementById('username').value = '';
    document.getElementById('seq1').value = '';
    document.getElementById('seq2').value = '';
    document.getElementById('results').innerHTML = '<p class="placeholder">Results will appear here...</p>';
}

function loadMyRecords() {
    const username = document.getElementById('records-username').value.trim();
    
    if (!username) {
        alert('Please enter a username');
        return;
    }
    
    showLoading();
    
    fetch(`/api/records/${username}`)
        .then(response => response.json())
        .then(data => {
            hideLoading();
            
            if (data.success) {
                displayRecords(data.records, 'my-records-content');
            } else {
                alert('Error: ' + data.error);
            }
        })
        .catch(error => {
            hideLoading();
            alert('Network error: ' + error);
        });
}

function loadAllRecords() {
    showLoading();
    
    fetch('/api/all-records')
        .then(response => response.json())
        .then(data => {
            hideLoading();
            
            if (data.success) {
                let html = `<p><strong>Total Records: ${data.total_records}</strong> | <strong>Total Users: ${data.total_users}</strong></p>`;
                html += '<div style="margin-top: 20px;">';
                
                data.records.forEach(record => {
                    html += `
                    <div class="record-item">
                        <div class="record-info">
                            <strong>${record.username}</strong> - ${record.seq_type} 
                            (Score: ${record.score}, Preset: ${record.preset})
                            <br>
                            <small>${record.timestamp}</small>
                        </div>
                        <button class="btn btn-danger" onclick="deleteRecord(${record.id})">Delete</button>
                    </div>
                    `;
                });
                
                html += '</div>';
                document.getElementById('all-records-content').innerHTML = html;
            } else {
                alert('Error: ' + data.error);
            }
        })
        .catch(error => {
            hideLoading();
            alert('Network error: ' + error);
        });
}

function displayRecords(records, containerId) {
    if (records.length === 0) {
        document.getElementById(containerId).innerHTML = '<p class="placeholder">No records found</p>';
        return;
    }
    
    let html = `<p><strong>Total: ${records.length} records</strong></p>`;
    html += '<div style="margin-top: 20px;">';
    
    records.forEach(record => {
        html += `
        <div class="record-item">
            <div class="record-info">
                <strong>[${record.id}]</strong> ${record.seq_type} 
                (Score: ${record.score}, Preset: ${record.preset})
                <br>
                <small>${record.timestamp}</small>
            </div>
            <button class="btn btn-danger" onclick="deleteRecord(${record.id})">Delete</button>
        </div>
        `;
    });
    
    html += '</div>';
    document.getElementById(containerId).innerHTML = html;
}

function deleteRecord(recordId) {
    if (!confirm('Are you sure you want to delete this record?')) {
        return;
    }
    
    showLoading();
    
    fetch(`/api/delete-record/${recordId}`, {
        method: 'DELETE'
    })
    .then(response => response.json())
    .then(data => {
        hideLoading();
        
        if (data.success) {
            alert('Record deleted successfully');
            loadAllRecords();
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(error => {
        hideLoading();
        alert('Network error: ' + error);
    });
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    console.log('Global Sequence Alignment Tool loaded');
});
