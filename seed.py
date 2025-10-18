import json
import csv
from app.database import SessionLocal, engine
from app.models import Base, User, Skill, UserRole

# This is a HACKATHON SHORTCUT for passwords
# In production, never do this. Use a password hashing library like passlib.
def get_hashed_password(username: str):
    return f"{username}_hashed_password"

def seed_database():
    print("Seeding database...")
    
    # Drop and recreate all tables (fresh start for the hackathon)
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # --- 1. Seed Skills ---
        # We use a set to avoid adding duplicate skills
        skill_names = set()
        with open('Functions & Skills.csv', mode='r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            print("working")
            skills_to_add = []
            for row in reader:
                skill_name = row.get('Function / Unit / Skill') # <-- This is your new column name
                skill_category = row.get('Specialisation / Unit', 'General') # <-- This is your other new column
                # This 'if' statement now skips blank rows and cleans up spaces
                if skill_name and skill_name.strip() and skill_name.strip() not in skill_names:
                    clean_skill_name = skill_name.strip()
                    skills_to_add.append(Skill(
                        name=clean_skill_name,
                        category=skill_category
                    ))
                    skill_names.add(clean_skill_name)
                    
            db.bulk_save_objects(skills_to_add)
            print(f"Added {len(skills_to_add)} skills.")

        # --- 2. Seed Users ---
        with open('Employee_Profiles.json', mode='r', encoding='utf-8') as f:
            employees = json.load(f)
            
            users_to_add = []
            
            # ✅ CORRECT INDENTATION
            # This loop is INSIDE the "with open" block
            for emp in employees:
                # Determine user role
                personal_info = emp.get('personal_info', {})
                employment_info = emp.get('employment_info', {})

                # Get the correct keys (all lowercase)
                email = personal_info.get('email')
                name = personal_info.get('name')
                position = employment_info.get('job_title')
                # --- END OF FIX ---

                # Determine user role
                role = UserRole.trainee # default
                if position == 'Manager':
                    role = UserRole.manager
                elif position == 'HR Business Partner':
                    role = UserRole.hr

                # Check for a valid email before processing
                if not email:
                    print(f"SKIPPING user: {name} (Reason: Missing Email)")
                    continue 

                username = email.split('@')[0]

                users_to_add.append(User(
                    username=username,
                    email=email,
                    full_name=name,
                    role=role,
                    hashed_password=get_hashed_password(username)
                ))

            db.bulk_save_objects(users_to_add)
            print(f"Added {len(users_to_add)} users.")

        # Commit all changes to the database
        db.commit()
        print("Successfully seeded database!")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()