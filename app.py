import os
from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# CORS configuration for OpenShift
if os.environ.get('FLASK_ENV') == 'production':
    CORS(app, origins=[os.environ.get('FRONTEND_URL', '*')])
else:
    CORS(app)

# Database configuration for OpenShift
def get_db_config():
    """Get database configuration from environment variables"""
    return {
        'host': os.environ.get('POSTGRESQL_SERVICE_HOST', 'postgresql'),
        'port': os.environ.get('POSTGRESQL_SERVICE_PORT', '5432'),
        'database': os.environ.get('POSTGRESQL_DATABASE', 'sampledb'),
        'user': os.environ.get('POSTGRESQL_USER', 'userT3L'),
        'password': os.environ.get('POSTGRESQL_PASSWORD', '2CPPIBH2nF5gyu2A')
    }

def get_db_connection():
    config = get_db_config()
    conn = psycopg2.connect(
        host=config['host'],
        port=config['port'],
        database=config['database'],
        user=config['user'],
        password=config['password'],
        connect_timeout=10
    )
    return conn

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint for OpenShift"""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT 1')
        cur.close()
        conn.close()
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'service': 'feedback-backend',
            'database': 'connected'
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.now().isoformat(),
            'service': 'feedback-backend',
            'database': 'disconnected',
            'error': str(e)
        }), 503


@app.route('/api/majors', methods=['GET'])
def get_majors():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute('SELECT id, name FROM majors ORDER BY name')
    majors = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(majors)

@app.route('/api/minors', methods=['GET'])
def get_minors():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute('SELECT id, name FROM minors ORDER BY name')
    minors = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(minors)

@app.route('/api/courses', methods=['GET'])
def get_courses():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute('SELECT id, name, code FROM courses ORDER BY semester, code')
    courses = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(courses)

@app.route('/api/professors', methods=['GET'])
def get_professors():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute('SELECT id, name FROM professors ORDER BY name')
    professors = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(professors)

@app.route('/api/feedback', methods=['GET', 'POST'])
def handle_feedback():
    if request.method == 'GET':
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute('''
            SELECT id, target_id, target_type, rating, comment, date, tags
            FROM feedback 
            ORDER BY date DESC
            LIMIT 50
        ''')
        feedbacks = cur.fetchall()
        cur.close()
        conn.close()
        return jsonify(feedbacks)
    
    elif request.method == 'POST':
        data = request.json
        
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('''
            INSERT INTO feedback (id, target_id, target_type, rating, comment, date, tags)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        ''', (
            f"fb_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            data['target_id'],
            data['target_type'],
            data['rating'],
            data['comment'],
            data['date'],
            data.get('tags', [])
        ))
        conn.commit()
        cur.close()
        conn.close()
        
        return jsonify({'message': 'Feedback submitted successfully'}), 201

@app.route('/api/feedback/stats', methods=['GET'])
def get_feedback_stats():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    stats = {}
    
    for target_type in ['course', 'professor', 'service']:
        cur.execute('''
            SELECT 
                target_id,
                AVG(rating) as average,
                COUNT(*) as count
            FROM feedback 
            WHERE target_type = %s
            GROUP BY target_id
        ''', (target_type,))
        
        type_stats = {}
        for row in cur.fetchall():
            type_stats[row['target_id']] = {
                'average': float(row['average']),
                'count': row['count']
            }
        
        stats[target_type + 's'] = type_stats
    
    cur.close()
    conn.close()
    return jsonify(stats)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)