from database import execute_query
import random
from datetime import datetime, timedelta

# Majors
MAJORS = [
    'Business Analytics',
    'Finance',
    'Marketing',
    'Accounting',
    'Information Technology'
]

# Minors
MINORS = [
    'Business Analytics',
    'Finance',
    'Marketing',
    'Accounting',
    'Information Technology',
    'International Relations',
    'Entrepreneurship'
]

# Courses
COURSES = [
    # Semester 1
    {'id': 'c1', 'name': 'Introduction to Business', 'code': 'BUS101', 'semester': 1, 'major': 'Common Core', 'minor': 'None'},
    {'id': 'c2', 'name': 'Microeconomics', 'code': 'ECO101', 'semester': 1, 'major': 'Common Core', 'minor': 'None'},
    {'id': 'c3', 'name': 'Calculus I', 'code': 'MAT101', 'semester': 1, 'major': 'Common Core', 'minor': 'None'},
    
    # Semester 3 - Business Analytics
    {'id': 'c4', 'name': 'Data Management', 'code': 'BA301', 'semester': 3, 'major': 'Business Analytics', 'minor': 'Business Analytics'},
    {'id': 'c5', 'name': 'Statistical Methods', 'code': 'BA302', 'semester': 3, 'major': 'Business Analytics', 'minor': 'Business Analytics'},

    # Semester 3 - Finance
    {'id': 'c6', 'name': 'Financial Markets', 'code': 'FIN301', 'semester': 3, 'major': 'Finance', 'minor': 'Finance'},
    {'id': 'c7', 'name': 'Corporate Finance I', 'code': 'FIN302', 'semester': 3, 'major': 'Finance', 'minor': 'Finance'},

    # Semester 4 - Business Analytics
    {'id': 'c8', 'name': 'Predictive Modeling', 'code': 'BA401', 'semester': 4, 'major': 'Business Analytics', 'minor': 'Business Analytics'},
    
    # Semester 4 - Marketing
    {'id': 'c9', 'name': 'Consumer Behavior', 'code': 'MKT301', 'semester': 4, 'major': 'Marketing', 'minor': 'Marketing'},
    {'id': 'c10', 'name': 'Digital Marketing', 'code': 'MKT302', 'semester': 4, 'major': 'Marketing', 'minor': 'Marketing'},

    # Semester 5 - IT
    {'id': 'c11', 'name': 'Database Systems', 'code': 'IT301', 'semester': 5, 'major': 'Information Technology', 'minor': 'Information Technology'},
    {'id': 'c12', 'name': 'Web Development', 'code': 'IT302', 'semester': 5, 'major': 'Information Technology', 'minor': 'Information Technology'},
]

# Professors
PROFESSORS = [
    {'id': 'p1', 'name': 'Dr. Sarah Ben Ali', 'department': 'Finance'},
    {'id': 'p2', 'name': 'Prof. Ahmed Karray', 'department': 'Business Analytics'},
    {'id': 'p3', 'name': 'Dr. Lina Tounsi', 'department': 'Marketing'},
]

# Services
SERVICES = [
    {'id': 's1', 'name': 'University Library'},
    {'id': 's2', 'name': 'Campus Cafeteria'},
    {'id': 's3', 'name': 'IT Helpdesk'},
    {'id': 's4', 'name': 'Student Affairs'},
]

def generate_feedback():
    """Generate random feedback"""
    feedbacks = []
    comments = [
        "Great course, learned a lot!",
        "The material was too dense for the time allotted.",
        "Professor is very engaging and helpful.",
        "The facilities need better maintenance.",
        "Highly recommended for anyone interested in this field.",
        "Average experience, could be improved.",
        "The practical examples were very useful.",
        "Exams were much harder than the lectures."
    ]
    
    all_tags = ['Quality', 'Difficulty', 'Support', 'Organization', 'Engagement']
    
    # Create feedback for courses
    for course in COURSES:
        for _ in range(random.randint(2, 5)):
            feedbacks.append({
                'target_id': course['id'],
                'target_type': 'course',
                'rating': random.randint(3, 5),
                'comment': random.choice(comments),
                'date': datetime.now() - timedelta(days=random.randint(1, 365)),
                'tags': random.sample(all_tags, random.randint(1, 3))
            })
    
    # Create feedback for professors
    for prof in PROFESSORS:
        for _ in range(random.randint(3, 7)):
            feedbacks.append({
                'target_id': prof['id'],
                'target_type': 'professor',
                'rating': random.randint(3, 5),
                'comment': random.choice(comments),
                'date': datetime.now() - timedelta(days=random.randint(1, 365)),
                'tags': random.sample(all_tags, random.randint(1, 3))
            })
    
    # Create feedback for services
    for service in SERVICES:
        for _ in range(random.randint(2, 4)):
            feedbacks.append({
                'target_id': service['id'],
                'target_type': 'service',
                'rating': random.randint(2, 5),
                'comment': random.choice(comments),
                'date': datetime.now() - timedelta(days=random.randint(1, 365)),
                'tags': random.sample(all_tags, random.randint(1, 3))
            })
    
    return feedbacks

def seed_database():
    try:
        print("🌱 Starting database seeding...")
        
        # Seed majors
        print("Seeding majors...")
        for major in MAJORS:
            query = "INSERT INTO majors (name) VALUES (%s) ON CONFLICT (name) DO NOTHING"
            execute_query(query, (major,), fetch=False)
        
        # Seed minors
        print("Seeding minors...")
        for minor in MINORS:
            query = "INSERT INTO minors (name) VALUES (%s) ON CONFLICT (name) DO NOTHING"
            execute_query(query, (minor,), fetch=False)
        
        # Seed courses
        print("Seeding courses...")
        for course in COURSES:
            query = """
                INSERT INTO courses (id, name, code, semester, major, minor)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING
            """
            execute_query(
                query,
                (course['id'], course['name'], course['code'], 
                 course['semester'], course['major'], course['minor']),
                fetch=False
            )
        
        # Seed professors
        print("Seeding professors...")
        for prof in PROFESSORS:
            query = """
                INSERT INTO professors (id, name, department)
                VALUES (%s, %s, %s)
                ON CONFLICT (id) DO NOTHING
            """
            execute_query(query, (prof['id'], prof['name'], prof['department']), fetch=False)
        
        # Seed services
        print("Seeding services...")
        for service in SERVICES:
            query = """
                INSERT INTO services (id, name)
                VALUES (%s, %s)
                ON CONFLICT (id) DO NOTHING
            """
            execute_query(query, (service['id'], service['name']), fetch=False)
        
        # Seed feedback
        print("Seeding feedback...")
        feedbacks = generate_feedback()
        for i, feedback in enumerate(feedbacks):
            query = """
                INSERT INTO feedback (id, target_id, target_type, rating, comment, date, tags)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            execute_query(
                query,
                (f'f{i}', feedback['target_id'], feedback['target_type'],
                 feedback['rating'], feedback['comment'], feedback['date'],
                 feedback['tags']),
                fetch=False
            )
        
        print("✅ Database seeded successfully!")
        print(f"   - {len(MAJORS)} majors")
        print(f"   - {len(MINORS)} minors")
        print(f"   - {len(COURSES)} courses")
        print(f"   - {len(PROFESSORS)} professors")
        print(f"   - {len(SERVICES)} services")
        print(f"   - {len(feedbacks)} feedback entries")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    seed_database()