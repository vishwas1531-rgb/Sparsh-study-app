import random
import streamlit as st

# ==========================================
# 1. APP CONFIG & STYLING
# ==========================================
st.set_page_config(
    page_title="NGO Study Hero", page_icon="🎓", layout="centered"
)

# Custom CSS for enhanced UI, icons, and colors
st.markdown(
    """
    <style>
    .stApp {
        background-color: #f8f9fa;
    }
    .main-header {
        font-size: 2.2rem;
        color: #1E3A8A;
        text-align: center;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    .badge-card {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        text-align: center;
        border: 1px solid #e5e7eb;
    }
    .quote-box {
        background-color: #EFF6FF;
        border-left: 5px solid #3B82F6;
        padding: 12px;
        border-radius: 4px;
        margin-bottom: 20px;
        font-style: italic;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# ==========================================
# 2. SESSION STATE INITIALIZATION
# ==========================================
if "student_name" not in st.session_state:
    st.session_state.student_name = ""
if "student_class" not in st.session_state:
    st.session_state.student_class = 1
if "page" not in st.session_state:
    st.session_state.page = "Home"

# Score & XP Tracking
if "xp" not in st.session_state:
    st.session_state.xp = 0
if "level" not in st.session_state:
    st.session_state.level = 1
if "correct_answers" not in st.session_state:
    st.session_state.correct_answers = 0
if "wrong_answers" not in st.session_state:
    st.session_state.wrong_answers = 0

# Math Quiz State
if "num1" not in st.session_state:
    st.session_state.num1 = 0
if "num2" not in st.session_state:
    st.session_state.num2 = 0
if "operator" not in st.session_state:
    st.session_state.operator = "+"
if "flashcard_idx" not in st.session_state:
    st.session_state.flashcard_idx = 0
if "show_flashcard_answer" not in st.session_state:
    st.session_state.show_flashcard_answer = False

# ==========================================
# 3. HELPER FUNCTIONS & DATA
# ==========================================
QUOTES = [
    "🌟 'The more that you read, the more things you will know!' — Dr. Seuss",
    "🚀 'Education is the passport to the future.' — Malcolm X",
    "💡 'You learn something new every day if you pay attention.'",
    "🌈 'Believe you can and you're halfway there.' — Theodore Roosevelt",
    "🎯 'Small progress every day adds up to big results!'",
]

SCIENCE_FLASHCARDS = [
    {
        "topic": "Photosynthesis",
        "fact": "Plants use sunlight, water, and air to make their own food!",
    },
    {
        "topic": "Gravity",
        "fact": "Gravity is the invisible force that pulls objects toward Earth.",
    },
    {
        "topic": "Water Cycle",
        "fact": "Water moves from the ocean to clouds and falls back as rain.",
    },
    {
        "topic": "Solar System",
        "fact": "There are 8 planets in our solar system orbiting the Sun.",
    },
    {
        "topic": "Human Body",
        "fact": "Your heart beats about 100,000 times a day to pump blood.",
    },
    {
        "topic": "Electricity",
        "fact": "Electricity is the flow of tiny electric charges called electrons.",
    },
    {
        "topic": "Magnets",
        "fact": "Magnets have a North and South pole. Opposite poles attract!",
    },
    {
        "topic": "Pollution",
        "fact": "Pollution happens when harmful things spoil the air, land, or water.",
    },
    {
        "topic": "Recycling",
        "fact": "Recycling turns used materials into new things to protect Earth.",
    },
    {
        "topic": "Food Chain",
        "fact": "A food chain shows how living things get food and energy.",
    },
    {
        "topic": "Plants",
        "fact": "Roots absorb water from soil while leaves absorb sunlight.",
    },
    {
        "topic": "Animals",
        "fact": "Animals are divided into herbivores, carnivores, and omnivores.",
    },
    {
        "topic": "Weather",
        "fact": "Weather is the daily condition of the air outside.",
    },
    {
        "topic": "Seasons",
        "fact": "Earth's tilt causes 4 seasons: Spring, Summer, Autumn, and Winter.",
    },
    {
        "topic": "Earth",
        "fact": "Earth is covered by about 71% water and is our home planet.",
    },
    {
        "topic": "Moon",
        "fact": "The Moon goes around the Earth and shines by reflecting Sun's light.",
    },
    {
        "topic": "Stars",
        "fact": "Stars are huge glowing balls of hot gas. The Sun is a star!",
    },
    {
        "topic": "Air",
        "fact": "Air is a mixture of gases, mainly Nitrogen and Oxygen.",
    },
    {
        "topic": "Water",
        "fact": "Water can exist in three states: solid (ice), liquid, and gas (steam).",
    },
    {
        "topic": "Energy",
        "fact": "Energy cannot be destroyed, only changed from one form to another.",
    },
]

WORD_DICTIONARY = {
    "Adapt": "To adjust or change to fit a new situation.",
    "Absorb": "To take in or soak up energy, liquid, or light.",
    "Atmosphere": "The layer of gas surrounding a planet.",
    "Biodiversity": "The variety of life in the world or in a habitat.",
    "Buoyancy": "The ability of an object to float in water.",
    "Capacity": "The maximum amount that something can contain.",
    "Climate": "The general weather conditions of a region over time.",
    "Community": "A group of people or living things sharing an area.",
    "Condensation": "Process where gas cools down and turns into liquid.",
    "Conservation": "Protecting and preserving natural resources.",
    "Density": "How much mass or weight is packed into a space.",
    "Ecosystem": "A biological community of interacting organisms.",
    "Evaporation": "Process where liquid turns into gas due to heat.",
    "Energy": "The power or ability to do work.",
    "Environment": "The surrounding conditions in which a plant/animal lives.",
    "Fossil": "Preserved remains of ancient plants or animals.",
    "Friction": "A force that slows down moving objects.",
    "Habitat": "The natural home or environment of an animal/plant.",
    "Humidity": "The amount of water vapor in the air.",
    "Hypothesis": "An educated guess or testable idea.",
    "Ignite": "To catch fire or cause something to burn.",
    "Inertia": "The tendency of an object to stay still or keep moving.",
    "Latitude": "Distance north or south of the equator.",
    "Longitude": "Distance east or west of the prime meridian.",
    "Magnetism": "Force exerted by magnets when they attract/repel.",
    "Migration": "Seasonal movement of animals from one region to another.",
    "Molecule": "A group of atoms bonded together.",
    "Navigation": "Finding the direction and path to a destination.",
    "Nutrient": "A substance that provides nourishment essential for growth.",
    "Orbit": "The curved path of a celestial object around a star or planet.",
    "Organism": "An individual animal, plant, or single-celled life form.",
    "Oxygen": "A gas essential for the respiration of living things.",
    "Photosynthesis": "Process by which green plants make food from sunlight.",
    "Precipitation": "Rain, snow, sleet, or hail that falls to the ground.",
    "Predicate": "The part of a sentence containing a verb and stating something about the subject.",
    "Prism": "A glass object that splits light into a rainbow.",
    "Reflection": "Bouncing back of light, heat, or sound without absorbing it.",
    "Refraction": "The bending of light as it passes through different substances.",
    "Renewable": "Energy from a source that does not run out (e.g., solar).",
    "Respiration": "Process of breathing and producing energy.",
    "Skeleton": "The internal framework of bones supporting a body.",
    "Solar": "Relating to or determined by the sun.",
    "Solution": "A mixture where a solid is evenly dissolved in a liquid.",
    "Species": "A group of living organisms consisting of similar individuals.",
    "Symmetry": "When two sides of something match completely in size and shape.",
    "Temperature": "A measure of how hot or cold something is.",
    "Texture": "The feel, appearance, or consistency of a surface.",
    "Thermometer": "An instrument used for measuring temperature.",
    "Velocity": "The speed of something in a given direction.",
    "Volume": "The amount of space that a substance or object occupies.",
}


def generate_math_problem():
    level = st.session_state.level
    ops = ["+", "-"]
    if level >= 2:
        ops.append("*")
    if level >= 3:
        ops.append("/")

    st.session_state.operator = random.choice(ops)
    max_num = level * 10

    if st.session_state.operator == "/":
        # Ensure integer division with clean numbers
        st.session_state.num2 = random.randint(1, max(2, level * 5))
        st.session_state.num1 = st.session_state.num2 * random.randint(
            1, max(2, level * 5)
        )
    elif st.session_state.operator == "*":
        st.session_state.num1 = random.randint(1, max(3, level * 4))
        st.session_state.num2 = random.randint(1, max(3, level * 4))
    else:
        st.session_state.num1 = random.randint(1, max_num)
        st.session_state.num2 = random.randint(1, max_num)
        if (
            st.session_state.operator == "-"
            and st.session_state.num2 > st.session_state.num1
        ):
            st.session_state.num1, st.session_state.num2 = (
                st.session_state.num2,
                st.session_state.num1,
            )


def reset_progress():
    st.session_state.xp = 0
    st.session_state.level = 1
    st.session_state.correct_answers = 0
    st.session_state.wrong_answers = 0
    generate_math_problem()
    st.success("Progress reset successfully!")


# ==========================================
# 4. SIDEBAR NAVIGATION & STATS
# ==========================================
st.sidebar.title("🎓 Navigation")

if st.session_state.student_name:
    st.sidebar.markdown(
        f"**Hero:** `{st.session_state.student_name}`  \n**Class:** `{st.session_state.student_class}`"
    )
    st.sidebar.markdown(
        f"⭐ **Level:** `{st.session_state.level}` | 🏆 **XP:** `{st.session_state.xp}`"
    )
    st.sidebar.divider()

st.session_state.page = st.sidebar.radio(
    "Go to", ["🏠 Home", "🎯 Math Quiz", "🌱 Science", "📖 Word Explorer", "🏆 Profile"]
)

# Daily Motivation Quote in Sidebar
st.sidebar.divider()
st.sidebar.subheader("💡 Daily Motivation")
st.sidebar.info(random.choice(QUOTES))

if st.sidebar.button("🔄 Reset All Data", help="Clear all XP and scores"):
    reset_progress()


# ==========================================
# 5. PAGE ROUTING & LOGIC
# ==========================================

# ---------------- HOME PAGE ----------------
if "🏠 Home" in st.session_state.page:
    st.markdown(
        "<h1 class='main-header'>🌟 NGO Study Hero 🌟</h1>",
        unsafe_allow_html=True,
    )
    st.write(
        "<p style='text-align: center;'>Interactive Learning Platform for Young Champions!</p>",
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        name = st.text_input(
            "👤 Enter Student Name:", value=st.session_state.student_name
        )
    with col2:
        cls = st.selectbox(
            "📚 Select Class (1-5):",
            [1, 2, 3, 4, 5],
            index=st.session_state.student_class - 1,
        )

    if st.button("🚀 Start Learning / Update Profile", use_container_width=True):
        if name.strip():
            st.session_state.student_name = name
            st.session_state.student_class = cls
            st.balloons()
            st.success(
                f"Welcome aboard, Hero {name}! Pick a module from the sidebar to begin."
            )
        else:
            st.warning("Please enter your name first!")

    if st.session_state.student_name:
        st.divider()
        st.markdown(f"### 👋 Hello, **{st.session_state.student_name}**!")
        st.write(
            "Ready to earn XP and level up? Here is what you can explore today:"
        )

        c1, c2, c3 = st.columns(3)
        c1.metric("🎯 Math Level", f"Level {st.session_state.level}")
        c2.metric("🌱 Flashcards", f"{len(SCIENCE_FLASHCARDS)} Topics")
        c3.metric("📖 Dictionary", f"{len(WORD_DICTIONARY)}+ Words")


# ---------------- MATH QUIZ ----------------
elif "🎯 Math Quiz" in st.session_state.page:
    st.title("🎯 Adaptive Math Quiz")

    if st.session_state.num1 == 0 and st.session_state.num2 == 0:
        generate_math_problem()

    # Progress bar towards next level
    xp_needed = st.session_state.level * 50
    current_level_xp = st.session_state.xp % 50
    st.write(f"**Level {st.session_state.level} Progress:**")
    st.progress(min(current_level_xp / 50.0, 1.0))

    # Quiz Interface
    st.subheader(
        f"Solve: {st.session_state.num1} {st.session_state.operator} {st.session_state.num2} = ?"
    )

    user_ans = st.number_input("Your Answer:", step=1, value=0, key="math_input")

    if st.button("Submit Answer", type="primary"):
        # Calculate correct answer
        if st.session_state.operator == "+":
            correct = st.session_state.num1 + st.session_state.num2
        elif st.session_state.operator == "-":
            correct = st.session_state.num1 - st.session_state.num2
        elif st.session_state.operator == "*":
            correct = st.session_state.num1 * st.session_state.num2
        else:
            correct = st.session_state.num1 // st.session_state.num2

        if user_ans == correct:
            st.success("🎉 Correct! +10 XP")
            st.session_state.correct_answers += 1
            st.session_state.xp += 10

            # Level adjustment
            if st.session_state.xp >= st.session_state.level * 50:
                st.session_state.level += 1
                st.balloons()
                st.toast(
                    f"🎉 LEVEL UP! You are now Level {st.session_state.level}!"
                )

            generate_math_problem()
            st.rerun()
        else:
            st.error(f"❌ Oops! The correct answer was {correct}.")
            st.session_state.wrong_answers += 1

    st.divider()
    # Quick Stats Counter
    col1, col2, col3 = st.columns(3)
    col1.metric("✅ Correct", st.session_state.correct_answers)
    col2.metric("❌ Wrong", st.session_state.wrong_answers)

    total = st.session_state.correct_answers + st.session_state.wrong_answers
    acc = (
        (st.session_state.correct_answers / total * 100) if total > 0 else 0.0
    )
    col3.metric("🎯 Accuracy", f"{acc:.1f}%")


# ---------------- SCIENCE FLASHCARDS ----------------
elif "🌱 Science" in st.session_state.page:
    st.title("🌱 Science Flashcards")

    total_cards = len(SCIENCE_FLASHCARDS)
    card = SCIENCE_FLASHCARDS[st.session_state.flashcard_idx]

    st.caption(f"Card {st.session_state.flashcard_idx + 1} of {total_cards}")

    # Flashcard UI Box
    with st.container():
        st.markdown(
            f"""
        <div style='background-color:#ffffff; padding: 30px; border-radius:12px; border:2px solid #3B82F6; text-align:center;'>
            <h2 style='color:#1E3A8A;'>🔬 {card['topic']}</h2>
        </div>
        """,
            unsafe_allow_html=True,
        )

        st.write("")

        # Toggle Answer Button
        btn_label = "🙈 Hide Fact" if st.session_state.show_flashcard_answer else "🔍 Reveal Fact"
        if st.button(btn_label, use_container_width=True):
            st.session_state.show_flashcard_answer = not st.session_state.show_flashcard_answer
            st.rerun()

        # Display Fact
        if st.session_state.show_flashcard_answer:
            fact_text = card["fact"]
            st.info(f"💡 **Fact:** {fact_text}")

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Previous", use_container_width=True):
            st.session_state.flashcard_idx = (
                st.session_state.flashcard_idx - 1
            ) % total_cards
            st.session_state.show_flashcard_answer = False
            st.rerun()
    with col2:
        if st.button("Next ➡️", use_container_width=True):
            st.session_state.flashcard_idx = (
                st.session_state.flashcard_idx + 1
            ) % total_cards
            st.session_state.show_flashcard_answer = False
            st.rerun()


# ---------------- WORD EXPLORER ----------------
elif "📖 Word Explorer" in st.session_state.page:
    st.title("📖 Word Explorer (Vocabulary Builder)")

    search_term = st.text_input("🔎 Search for a word:", "").strip().capitalize()

    if search_term:
        filtered_words = {
            k: v
            for k, v in WORD_DICTIONARY.items()
            if search_term.lower() in k.lower()
        }
    else:
        filtered_words = WORD_DICTIONARY

    st.write(f"Showing **{len(filtered_words)}** words:")

    # Display vocabulary in expandable widgets
    for word, definition in filtered_words.items():
        with st.expander(f"📌 **{word}**"):
            st.write(f"**Meaning:** {definition}")


# ---------------- STUDENT PROFILE ----------------
elif "🏆 Profile" in st.session_state.page:
    st.title("🏆 Student Profile & Achievements")

    if not st.session_state.student_name:
        st.warning("Please set your Student Name on the Home Page first!")
    else:
        st.subheader(f"🎴 Hero Card: {st.session_state.student_name}")

        col1, col2, col3 = st.columns(3)
        col1.metric("📚 Class", st.session_state.student_class)
        col2.metric("⭐ Level", st.session_state.level)
        col3.metric("🏆 Total XP", st.session_state.xp)

        st.divider()

        total = (
            st.session_state.correct_answers + st.session_state.wrong_answers
        )
        acc = (
            (st.session_state.correct_answers / total * 100)
            if total > 0
            else 0.0
        )

        st.markdown("### 📊 Quiz Performance")
        p1, p2, p3 = st.columns(3)
        p1.metric("✅ Correct Answers", st.session_state.correct_answers)
        p2.metric("❌ Wrong Answers", st.session_state.wrong_answers)
        p3.metric("🎯 Accuracy", f"{acc:.1f}%")

        st.divider()

        # Badges & Achievements
        st.markdown("### 🏅 Earned Badges")
        b1, b2, b3 = st.columns(3)

        with b1:
            if st.session_state.xp >= 50:
                st.success("🥉 **Math Rookie**\n\nEarned 50+ XP")
            else:
                st.gray("🔒 **Math Rookie**\n\nReach 50 XP")

        with b2:
            if st.session_state.level >= 3:
                st.success("🥈 **Rising Scholar**\n\nReach Level 3")
            else:
                st.gray("🔒 **Rising Scholar**\n\nReach Level 3")

        with b3:
            if acc >= 80 and total >= 10:
                st.success("🥇 **Sharpshooter**\n\n80%+ Accuracy (Min 10 Qs)")
            else:
                st.gray("🔒 **Sharpshooter**\n\nMaintain 80% accuracy")

        st.divider()

        # Certificate Message Trigger
        if st.session_state.xp >= 100 or (acc >= 90 and total >= 10):
            st.balloons()
            st.markdown(
                f"""
            <div style="background-color: #D1FAE5; padding: 20px; border-radius: 10px; border: 2px solid #10B981; text-align: center;">
                <h2>🎓 CONGRATULATIONS, {st.session_state.student_name.upper()}! 🎓</h2>
                <p>You have demonstrated outstanding learning performance in Class {st.session_state.student_class}!</p>
                <p><strong>Official NGO Study Hero Certificate of Excellence Achieved!</strong></p>
            </div>
            """,
                unsafe_allow_html=True,
            )
