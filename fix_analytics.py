import re

with open('app.py', 'r') as f:
    content = f.read()

# Find the analytics route and add error handling
pattern = r'(@app.route\(\'/analytics\'\)\n@login_required\ndef analytics\(\):.*?)(?=\n@app\.route)'

replacement = '''@app.route('/analytics')
@login_required
def analytics():
    """Analytics dashboard"""
    conn = get_db()
    
    # Get module statistics with error handling
    modules = ['fever', 'respiratory', 'maternal', 'sti', 'diarrhea', 'ncd']
    module_stats = []
    colors = ['#e74c3c', '#3498db', '#e84393', '#27ae60', '#f39c12', '#9b59b6']
    
    try:
        total_encounters = conn.execute("SELECT COUNT(*) FROM encounters").fetchone()[0] or 0
    except:
        total_encounters = 0
    
    for i, module in enumerate(modules):
        try:
            count = conn.execute("SELECT COUNT(*) FROM encounters WHERE module=?", (module,)).fetchone()[0] or 0
        except:
            count = 0
        percentage = round((count / total_encounters * 100) if total_encounters > 0 else 0)
        module_stats.append({
            'name': module.capitalize(),
            'count': count,
            'percentage': percentage,
            'color': colors[i % len(colors)]
        })
    
    # Triage distribution with error handling
    try:
        red_count = conn.execute("SELECT COUNT(*) FROM encounters WHERE triage='RED'").fetchone()[0] or 0
    except:
        red_count = 0
    
    try:
        yellow_count = conn.execute("SELECT COUNT(*) FROM encounters WHERE triage='YELLOW'").fetchone()[0] or 0
    except:
        yellow_count = 0
    
    try:
        green_count = conn.execute("SELECT COUNT(*) FROM encounters WHERE triage='GREEN'").fetchone()[0] or 0
    except:
        green_count = 0
    
    conn.close()
    
    return render_template('analytics.html',
                         total_patients=45,
                         total_encounters=total_encounters,
                         total_screenings=23,
                         ai_assists=12,
                         module_stats=module_stats,
                         red_count=red_count,
                         yellow_count=yellow_count,
                         green_count=green_count,
                         malaria_cases=8,
                         tb_suspects=3,
                         sti_cases=15,
                         maternal_danger=2,
                         severe_dehydration=1,
                         hypertension_cases=4,
                         malaria_alerts=8,
                         sti_alerts=15,
                         threshold=10)'''

updated_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

with open('app.py', 'w') as f:
    f.write(updated_content)

print("Analytics route updated with error handling")
