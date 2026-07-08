import re

# Read the current app.py
with open('app.py', 'r') as f:
    content = f.read()

# Find the dashboard route and replace with error-handled version
pattern = r'(@app.route\(\'/dashboard\'\)\n@login_required\ndef dashboard\(\):.*?)(?=\n@app\.route)'
replacement = '''@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard with statistics"""
    conn = get_db()
    try:
        patients_count = conn.execute("SELECT COUNT(DISTINCT patient_id) FROM encounters").fetchone()[0] or 0
    except:
        patients_count = 0
    
    try:
        encounters_count = conn.execute("SELECT COUNT(*) FROM encounters").fetchone()[0] or 0
    except:
        encounters_count = 0
    
    try:
        screenings_count = conn.execute("SELECT COUNT(*) FROM screenings").fetchone()[0] or 0
    except:
        screenings_count = 0
    
    try:
        ai_assists = conn.execute("SELECT COUNT(*) FROM encounters WHERE ai_used=1").fetchone()[0] or 0
    except:
        ai_assists = 0
    
    # Recent screenings with error handling
    try:
        recent_screenings = conn.execute('''
            SELECT * FROM screenings 
            ORDER BY screening_date DESC 
            LIMIT 5
        ''').fetchall()
    except:
        recent_screenings = []
    
    conn.close()
    
    return render_template('dashboard.html',
                         patients_count=patients_count,
                         encounters_count=encounters_count,
                         screenings_count=screenings_count,
                         ai_assists=ai_assists,
                         recent_screenings=recent_screenings,
                         username=session.get('username'))'''

# Replace the dashboard route
updated_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

# Write back
with open('app.py', 'w') as f:
    f.write(updated_content)

print("Dashboard route updated with error handling")
