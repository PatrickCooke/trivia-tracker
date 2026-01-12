"""
Trivia Question Tracker - Import All Questions
Imports all questions from your trivia night into the database
"""

from database import get_db, init_db
from models import Host, Question
from datetime import date
import json


def create_default_host():
    """Create a default host if none exists"""
    with get_db() as db:
        host = db.query(Host).first()
        if not host:
            host = Host(
                name="Default Host",
                email=None,
                date_onboarded=date.today(),
                notes="Auto-created host"
            )
            db.add(host)
            db.commit()
            db.refresh(host)
            print(f"✅ Created default host with ID: {host.id}\n")
        return host.id


def add_question(category, question_text, correct_answer, points=1, 
                is_multi_part=False, multi_part_data=None, notes=None):
    """Add a single question to the database"""
    host_id = create_default_host()
    
    with get_db() as db:
        question = Question(
            question_text=question_text,
            correct_answer=correct_answer,
            category=category,
            points_possible=points,
            date_created=date.today(),
            created_by_host_id=host_id,
            is_multi_part=is_multi_part,
            multi_part_details=json.dumps(multi_part_data) if multi_part_data else None,
            notes=notes
        )
        db.add(question)
        db.commit()
        db.refresh(question)
        return question.id


def import_all_questions():
    """Import all questions from your trivia night"""
    
    print("=" * 80)
    print("IMPORTING ALL TRIVIA QUESTIONS")
    print("=" * 80)
    print()
    
    question_count = 0
    
    # ========== ROUND 1: HISTORY ==========
    print("📚 Round 1: History")
    
    add_question(
        category="History",
        question_text="If you were to find yourself vacationing in downtown Cairo, Egypt and were to look SouthWest towards Giza, how many pyramids would you see?",
        correct_answer="3",
        points=1
    )
    question_count += 1
    
    add_question(
        category="History",
        question_text="What country gifted the Statue of Liberty to the United States and when was it dedicated (points for within 4 years)?",
        correct_answer="France, 1886",
        points=2,
        notes="Accept dates between 1882-1890"
    )
    question_count += 1
    
    add_question(
        category="History",
        question_text="In what year did Christopher Columbus first arrive in the Americas, and what Nation financed the trip?",
        correct_answer="1492, Spain",
        points=2
    )
    question_count += 1
    
    add_question(
        category="History",
        question_text="If you find yourself flying and the pilot announces that you are over the Bermuda Triangle, what body of water would you be flying above?",
        correct_answer="Atlantic Ocean",
        points=1
    )
    question_count += 1
    
    add_question(
        category="History",
        question_text="Starbucks opened its doors in Seattle in 1971. Its first expansion outside the United States was to Vancouver, Canada in 1987. When and in what country did the first Starbucks open outside of North America?",
        correct_answer="Japan, 1996",
        points=2
    )
    question_count += 1
    
    add_question(
        category="History",
        question_text="What is the smallest US state by area, and can you guess the area in square miles (points to those within 100 sq miles)?",
        correct_answer="Rhode Island (1214 sq miles)",
        points=2,
        notes="1 point for Rhode Island, 1 bonus for area within 100 sq miles (1114-1314)"
    )
    question_count += 1
    
    add_question(
        category="History",
        question_text="The Colosseum was a magnificent feat of engineering, that was sadly created to entertain the masses with violence. In what city would you find the Colosseum? An extra point if you can name either Emperor who oversaw its construction.",
        correct_answer="Rome, either Vespasian or Titus",
        points=2,
        notes="1 point for Rome, 1 bonus for naming Vespasian or Titus"
    )
    question_count += 1
    
    add_question(
        category="History",
        question_text="Starting with the First Flag of the united states, the design of the American flag has been surprisingly consistent, with 13 stripes and a blue field to contain stars to represent each state in the union. Including the First Flag, created in 1777, how many iterations of the flag have there been? A bonus point if you can guess the year which the current version of the flag was adopted.",
        correct_answer="27 versions, 1960",
        points=2,
        notes="1 point for 27 versions, 1 bonus for year 1960"
    )
    question_count += 1
    
    # Multi-part: Historical Documents
    add_question(
        category="History",
        question_text="Historical Documents: Arrange these in chronological order from earliest to latest",
        correct_answer="1. The Magna Carta (1215), 2. The Declaration of Independence (1776), 3. The Articles of Confederation (1781), 4. The Constitution of the United States (1787), 5. The Federalist Papers (1787-1788), 6. The Bill of Rights (1791), 7. The Emancipation Proclamation (1863)",
        points=7,
        is_multi_part=True,
        multi_part_data={
            "type": "ordering",
            "items": [
                "The Magna Carta (1215)",
                "The Declaration of Independence (1776)",
                "The Articles of Confederation (1781)",
                "The Constitution of the United States (1787)",
                "The Federalist Papers (1787-1788)",
                "The Bill of Rights (1791)",
                "The Emancipation Proclamation (1863)"
            ],
            "scoring": "1 point per item in correct position"
        }
    )
    question_count += 1
    
    print(f"   Added 9 History questions\n")
    
    # ========== ROUND 2: BIBLE ==========
    print("📖 Round 2: Bible")
    
    add_question(
        category="Bible",
        question_text="What was the name of the Garden where Adam and Eve lived before their sin-caused eviction? Bonus point if you can name the offense-causing plant.",
        correct_answer="Garden of Eden, the Tree of the Knowledge of Good and Evil",
        points=2,
        notes="1 point for Garden of Eden, 1 bonus for the tree"
    )
    question_count += 1
    
    add_question(
        category="Bible",
        question_text="Where is the shortest verse in the bible found? 3 points, 1 for each correct guess on Book, Chapter, and Verse",
        correct_answer="John 11:35",
        points=3,
        notes="1 point each for Book, Chapter, and Verse"
    )
    question_count += 1
    
    add_question(
        category="Bible",
        question_text="How many books in the New Testament?",
        correct_answer="27",
        points=1
    )
    question_count += 1
    
    add_question(
        category="Bible",
        question_text="Who built the ark? Bonus point if you know the type of wood it was built from.",
        correct_answer="Noah, Gopher wood",
        points=2,
        notes="1 point for Noah, 1 bonus for Gopher wood (accept 'goper')"
    )
    question_count += 1
    
    add_question(
        category="Bible",
        question_text="Who was swallowed by a large fish? Bonus point if you can name the port he sailed from to bail on God's mission for him.",
        correct_answer="Jonah, Joppa",
        points=2,
        notes="1 point for Jonah, 1 bonus for Joppa (also accept Jaffa or Joppe)"
    )
    question_count += 1
    
    add_question(
        category="Bible",
        question_text="On what mountain did Moses receive the Ten Commandments?",
        correct_answer="Mount Sinai",
        points=1
    )
    question_count += 1
    
    add_question(
        category="Bible",
        question_text="How many Days and Nights did it rain during the great Flood? Bonus point if you can correctly guess Noah's age when the flood started.",
        correct_answer="40 days and nights, 600 years old",
        points=2,
        notes="1 point for 40, 1 bonus for 600 years old"
    )
    question_count += 1
    
    add_question(
        category="Bible",
        question_text="The apostle Peter is called by Jesus as he was working his day job as a fisherman. Can you name the other 3 disciples who worked with Peter?",
        correct_answer="Andrew, James, John",
        points=3,
        notes="1 point for each disciple"
    )
    question_count += 1
    
    # Multi-part: Judges ordering
    add_question(
        category="Bible",
        question_text="Arrange these biblical judges in the order they occurred",
        correct_answer="1. Ehud, 2. Deborah, 3. Gideon, 4. Jair, 5. Jephthah, 6. Samson",
        points=6,
        is_multi_part=True,
        multi_part_data={
            "type": "ordering",
            "items": [
                "Ehud - the left-handed judge who defeated the Moabites",
                "Deborah - the prophetess who held court under a palm tree",
                "Gideon - who defeated the Midianites with only 300 men",
                "Jair - who had 30 sons riding 30 donkeys who controlled 30 towns",
                "Jephthah - who defeated the Ammonites after making a tragic vow",
                "Samson - whose strength came from his uncut hair"
            ],
            "scoring": "1 point per judge in correct position"
        }
    )
    question_count += 1
    
    print(f"   Added 9 Bible questions\n")
    
    # ========== ROUND 3: POP CULTURE ==========
    print("🎬 Round 3: Pop Culture")
    
    add_question(
        category="Pop Culture",
        question_text="Chronologically speaking, the first Star Wars Movie was released in 1977. For 2 points, what is the episode number and subtitle of that movie?",
        correct_answer="Episode 4: A New Hope",
        points=2,
        notes="Accept 'IV' for episode number"
    )
    question_count += 1
    
    add_question(
        category="Pop Culture",
        question_text="Later this year, Marvel Studios is releasing Avengers: Doomsday, which is the 5th Avengers movie of the Marvel Cinematic universe. Most of you know the Avengers started as a comic book series and it was published in 1963. Can you name the five heroes who founded the team? 1 point for each.",
        correct_answer="Iron Man, Hulk, Thor, Ant-Man, Wasp",
        points=5,
        notes="1 point per hero"
    )
    question_count += 1
    
    add_question(
        category="Pop Culture",
        question_text="After releasing cutting-edge consoles like the N64 and GameCube, Nintendo switched gears. Instead of pushing hardware and graphics, Nintendo used the Wii to explore innovative new ways to play games. In what year did Nintendo release the Wii? Bonus point if you can name all 5 activities featured in Wii Sports games, which was bundled with the system.",
        correct_answer="2006, Tennis, Golf, Bowling, Boxing, Baseball",
        points=6,
        notes="1 point for year 2006, 1 point for each sport (5 total)"
    )
    question_count += 1
    
    add_question(
        category="Pop Culture",
        question_text="In 1999, the first Blackberry phone was released and offered uninterrupted access to email, anywhere. This changed the way people used mobile phones for better or for worse. A few years later, Apple released a little product called the iPhone to compete in the mobile phone market. What year was the first iPhone released? Bonus points if you can name the year where T-Mobile released the very first commercially available device with android, which was called the HTC Dream.",
        correct_answer="2007, 2008",
        points=2,
        notes="1 point for iPhone (2007), 1 bonus for HTC Dream (2008)"
    )
    question_count += 1
    
    add_question(
        category="Pop Culture",
        question_text="On May 31st, 2000, a little show filmed on the island of Borneo premiered on CBS, featuring 16 'castaways' and the host Jeff Probst. I'm not sure anyone knew how big a success the show would prove to be. With a new season set to start airing at the end of February, how many seasons have already aired? How many different 'castaways'/contestants have competed on the show?",
        correct_answer="49 seasons, 751 people",
        points=2,
        notes="1 point for seasons, 1 point for contestant count"
    )
    question_count += 1
    
    add_question(
        category="Pop Culture",
        question_text="Music culture icon Taylor Swift wrapped her Eras tour at the end of 2024. How many shows were played over the course of the tour, and a bonus point if you can guess how many cities?",
        correct_answer="149 shows, 51 cities",
        points=2,
        notes="1 point for shows, 1 bonus for cities"
    )
    question_count += 1
    
    add_question(
        category="Pop Culture",
        question_text="What is the name of James Cameron's famous 1997 disaster movie? It was a big deal at the time, so bonus point if you can guess how many consecutive weeks it spent as #1 at the box office.",
        correct_answer="Titanic, 15 weeks",
        points=2,
        notes="1 point for Titanic, 1 bonus for 15 weeks"
    )
    question_count += 1
    
    add_question(
        category="Pop Culture",
        question_text="What cartoon character lives in a pineapple under the sea? Bonus point if you can guess the number of movies which premiered in theaters featuring this character's name in the title.",
        correct_answer="SpongeBob SquarePants, 4 movies",
        points=2,
        notes="1 point for SpongeBob, 1 bonus for 4 movies"
    )
    question_count += 1
    
    # Multi-part: James Bond actors
    add_question(
        category="Pop Culture",
        question_text="Over the course of 25 movies officially produced by Eon Productions, we have seen the secret agent James Bond portrayed by 6 different actors. Please list the 6 actors in order of who played James Bond first to who has played him most recently.",
        correct_answer="1. Sean Connery, 2. George Lazenby, 3. Roger Moore, 4. Timothy Dalton, 5. Pierce Brosnan, 6. Daniel Craig",
        points=6,
        is_multi_part=True,
        multi_part_data={
            "type": "ordering",
            "items": [
                "Sean Connery",
                "George Lazenby",
                "Roger Moore",
                "Timothy Dalton",
                "Pierce Brosnan",
                "Daniel Craig"
            ],
            "scoring": "1 point per actor in correct position"
        }
    )
    question_count += 1
    
    print(f"   Added 9 Pop Culture questions\n")
    
    # ========== ROUND 4: SCIENCE ==========
    print("🔬 Round 4: Science")
    
    add_question(
        category="Science",
        question_text="A, B, O, negative, positive: these are all ways to describe Blood Type. What is the most rare blood type among Humans?",
        correct_answer="AB-Negative",
        points=1
    )
    question_count += 1
    
    add_question(
        category="Science",
        question_text="Who was the first Woman to win a Nobel Prize, and a bonus point if you can guess the year she received the award.",
        correct_answer="Marie Curie, 1903",
        points=2,
        notes="1 point for Marie Curie, 1 bonus for year 1903"
    )
    question_count += 1
    
    add_question(
        category="Science",
        question_text="As you may know, most plants absorb sunlight and carbon dioxide to produce food. What is this process called? For a bonus point, what is the molecule within plants that absorbs light energy?",
        correct_answer="Photosynthesis, Chlorophyll",
        points=2,
        notes="1 point for Photosynthesis, 1 bonus for Chlorophyll"
    )
    question_count += 1
    
    add_question(
        category="Science",
        question_text="What natural disaster is measured with the Richter Scale? Bonus point if you can guess the highest recorded value of an instance of this natural disaster.",
        correct_answer="Earthquakes, 9.5",
        points=2,
        notes="1 point for Earthquakes, 1 bonus for 9.5 (1960 Chile earthquake)"
    )
    question_count += 1
    
    add_question(
        category="Science",
        question_text="What is the largest organ in the human body?",
        correct_answer="Skin",
        points=1
    )
    question_count += 1
    
    add_question(
        category="Science",
        question_text="Octopuses are weird animals. They have a form of active camouflage, they produce an ink they can use for defense and movement, and they have 8 arms. They also have an unusual number of hearts, how many? For a bonus point, what color is their blood?",
        correct_answer="3 hearts, blue blood",
        points=2,
        notes="1 point for 3 hearts, 1 bonus for blue blood"
    )
    question_count += 1
    
    add_question(
        category="Science",
        question_text="Back in 2006, Pluto was demoted from planet to dwarf planet, which leaves this solar system with 8 planets. Of those remaining planets, which planet has the most moons, which number at 274 moons based on discoveries as of 2024? Additionally, there are two planets with no moons, can you name both for an extra point?",
        correct_answer="Saturn (most moons), Mercury and Venus (no moons)",
        points=2,
        notes="1 point for Saturn, 1 bonus for Mercury AND Venus"
    )
    question_count += 1
    
    add_question(
        category="Science",
        question_text="In 1961, the USSR kicked off the space race by putting the first human, Yuri Gagarin, into space. The US responded weeks later by sending Alan Shepard into space. In 1968, the US won the space race when Neil Armstrong and Buzz Aldrin landed on the moon. What was the name of the mission crewed by Armstrong, Aldrin, and Pilot Michael Collins? How many total missions resulted in successful Moon Landings?",
        correct_answer="Apollo 11, 7 missions",
        points=2,
        notes="Note: The moon landing was in 1969, not 1968. 1 point for Apollo 11, 1 point for 7 missions"
    )
    question_count += 1
    
    # Multi-part: Animal groupings
    add_question(
        category="Science",
        question_text="Match the Animal with the proper name of its grouping",
        correct_answer="Murder=Crows, Congregation=Alligators, Business=Ferrets, Ostentation=Peacocks, Flamboyance=Flamingos, Labor=Moles, Shadow=Jaguars",
        points=7,
        is_multi_part=True,
        multi_part_data={
            "type": "matching",
            "pairs": {
                "Murder": "Crows",
                "Congregation": "Alligators",
                "Business": "Ferrets",
                "Ostentation": "Peacocks",
                "Flamboyance": "Flamingos",
                "Labor": "Moles",
                "Shadow": "Jaguars"
            },
            "scoring": "1 point per correct match"
        }
    )
    question_count += 1
    
    print(f"   Added 9 Science questions\n")
    
    # ========== SUMMARY ==========
    print("=" * 80)
    print(f"✅ IMPORT COMPLETE!")
    print(f"📊 Total Questions Imported: {question_count}")
    print("=" * 80)
    print()
    print("Breakdown by category:")
    
    with get_db() as db:
        categories = db.query(Question.category, 
                            db.func.count(Question.id).label('count'),
                            db.func.sum(Question.points_possible).label('total_points')
                            ).group_by(Question.category).all()
        
        for cat, count, points in categories:
            print(f"  {cat}: {count} questions, {points} total points")
    
    print()


if __name__ == "__main__":
    # Initialize database
    print("Initializing database...")
    init_db()
    print()
    
    # Import all questions
    import_all_questions()
    
    print("\n🎉 All questions have been imported successfully!")
    print("\nYou can now:")
    print("  - View questions in the database")
    print("  - Start building the FastAPI backend")
    print("  - Create events and track answers")