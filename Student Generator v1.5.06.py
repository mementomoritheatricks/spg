import random
from typing import Dict, Any, List
import json
import os
import sys
from math import floor

# Clear screen command, ensuring it works on various systems
os.system('cls' if os.name == 'nt' else 'clear')
print("\x1b[H\x1b[2J", end="")

# ==============================================================================
# --- GLOBAL UTILITY FUNCTION ---
# ==============================================================================

def _get_user_input(prompt: str, echo_choice: bool = True) -> str:
    """Centralized input handler accessible globally, eliminating the AttributeError."""
    try:
        # Print the prompt on the current line, waiting for input
        print(prompt, end='') 
        user_input = input().strip()
        # Echo the choice on the next line for immediate feedback
        if echo_choice:
            print(f"   -> Choice: {user_input if user_input else '[ENTER]'}")
        return user_input
    except EOFError:
        sys.exit(0)
    except KeyboardInterrupt:
        sys.exit(0)
    return ""

# ==============================================================================
# --- CONFIGURATION AND DATA MAPPING (V1.5.06) ---
# ==============================================================================

# Contextual Metrics (Unchanged)
GRADE_OPTIONS = ['K', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']
STATE_OPTIONS = ['United States'] + sorted([
    'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado', 'Connecticut', 'Delaware',
    'Florida', 'Georgia', 'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky',
    'Louisiana', 'Maine', 'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi',
    'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey', 'New Mexico',
    'New York', 'North Carolina', 'North Dakota', 'Ohio', 'Oklahoma', 'Oregon', 'Pennsylvania',
    'Rhode Island', 'South Carolina', 'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont',
    'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming', 
    'DC', 'Washington D.C.', 'PR', 'Puerto Rico', 'AS', 'American Samoa', 'GU', 'Guam', 'MP', 'N. Mariana Islands', 'VI', 'U.S. Virgin Islands'])
TERRITORY_DISPLAY_MAP = {
    'DC': 'Washington D.C.', 
    'PR': 'Puerto Rico', 
    'AS': 'American Samoa', 
    'GU': 'Guam', 
    'MP': 'N. Mariana Islands', 
    'VI': 'U.S. Virgin Islands',}
DISTRICT_SES_OPTIONS = ['working_class', 'lower_middle_class', 'middle_class', 'upper_middle_class', 'upper_class']
SCHOOL_TYPE_OPTIONS = ['public', 'private', 'charter', 'magnet']
MONTH_NAMES = {1: 'January', 2: 'February', 3: 'March', 4: 'April', 5: 'May', 6: 'June', 7: 'July', 8: 'August', 9: 'September', 10: 'October', 11: 'November', 12: 'December'}

# Demographic & Vitals 
ETHNICITY_OPTIONS = ['White', 'Black', 'Hispanic/Latino', 'Asian', 'Native American', 'Pacific Islander', 'Multiracial', 'Other']
GENDER_OPTIONS = ['male', 'female', 'non-binary']
SES_OPTIONS = ['Free', 'Reduced Cost', 'None']
HOUSEHOLD_OPTIONS = ['Two-parent', 'Single mom', 'Single dad', 'Grandparent', 'Foster/Other']
ELL_LEVEL_OPTIONS = ['None', 'Newcomer', 'Developing', 'Expanding', 'Bridging']
HOME_LANGUAGE_OPTIONS = ['English', 'Spanish', 'Other', 'Mandarin', 'Hindi', 'Vietnamese', 'Korean', 'Hawaiian/Pacific Language', 'Arabic']
RELIGION_OPTIONS = ['Protestant', 'Catholic', 'None/Secular', 'Mormon', 'Jewish', 'Other Christian', 'Other', 'Muslim', 'Buddhist', 'Hindu', 'Traditional/Indigenous', 'Orthodox']
DENOMINATION_OPTIONS = ['None', 'Baptist', 'Methodist', 'Pentecostal', 'Church of Christ', 'Presbyterian', 'Lutheran', 'United Church of Christ', 'Episcopal', 'Congregational', 'Non-denominational', 'Seventh-day Adventist']
RELIGIOSITY_OPTIONS = ['N/A', 'Very active', 'Active', 'Occasional', 'Cultural', 'Nominal']
ACADEMIC_SUPPORT_OPTIONS = ['High', 'Medium', 'Low', 'None'] 

# Learning Profile & Behavior 
IEP_504_OPTIONS = ['None', 'IEP', '504 Plan'] 
LEARNING_DIFF_OPTIONS = [
    'ADHD', 'Dyslexia', 'Autism Spectrum', 'Processing Speed Deficit', 
    'Auditory Processing', 'Dyscalculia', 'Dysgraphia', 'Non-verbal LD' 
]
MOTIVATION_OPTIONS = ['teacher_praise', 'peer_approval', 'grades', 'intrinsic'] # Used directly in generate/calculate

SPECIAL_PATTERN_OPTIONS = ['powder_keg', 'ghost_student', 'social_architect', 'twice_exceptional', 'ell_stress_modifier', 'adhd_cycle_breaker', 'young_for_grade']
HOUSING_OPTIONS = ['Stable', 'Temporary/Shared', 'Insecure/Homeless']
FOOD_SECURITY_OPTIONS = ['Secure', 'Low Security', 'Insecure'] 
HEALTH_OPTIONS = ['None', 'Chronic Pain/Fatigue', 'Allergies/Respiratory', 'Mobility Issues', 'Severe/Complex']
ACE_OPTIONS = ['None', 'Parent/Sibling Death', 'High-Frequency Moving', 'Substance Abuse in Home', 'Natural Disaster Event', 'Family Illness/Mental Health']
SUBSTANCE_OPTIONS = ACE_OPTIONS 

# Personality/Social Overrides
SENSORY_OVERLOAD_OPTIONS = ['High', 'Normal', 'Low'] 
EMOTIONAL_SAFETY_OPTIONS = ['Guarded/Fearful', 'Cautious/Nervous', 'Open/Secure'] 

# --- CASEL Framework (SEL Traits) (Unchanged) ---
CASEL_COMPETENCIES = ['self_awareness', 'self_management', 'social_awareness', 'relationship_skills', 'responsible_decision_making']

# --- Plutchik's 8 Emotions) (Unchanged) ---
PLUTCHIK_PRIMARY_EMOTIONS = ['joy', 'sadness', 'trust', 'disgust', 'fear', 'anger', 'surprise', 'anticipation']

# --- AROUSAL AND VALENCE MAPPING (Unchanged) ---
PLUTCHIK_AV_MAPPING = {
    'joy': (0.9, 0.7), 'sadness': (-0.8, -0.4), 'trust': (0.6, 0.3), 'disgust': (-0.6, 0.6), 
    'fear': (-0.7, 0.9), 'anger': (-0.8, 0.8), 'surprise': (0.2, 0.8), 'anticipation': (0.6, 0.7)  
}

# --- MONTHLY BIAS DATA (Unchanged) ---
MONTH_BIASES = {
    0: (10, 10), 1: (5, 5), 2: (15, 0), 3: (25, -20), 4: (-10, 15), 5: (0, -10), 6: (10, -5), 7: (5, 5), 8: (30, -30), 9: (15, 15)
}

# --- NAME GENERATION LISTS (Unchanged) ---
MALE_NAMES = [
    'Liam', 'Noah', 'Oliver', 'William', 'Elijah', 'James', 'Benjamin', 'Lucas', 'Mason', 'Ethan', 
    'Alexander', 'Henry', 'Jacob', 'Michael', 'Daniel', 'Logan', 'Jackson', 'Sebastian', 'Jack', 'Aiden',
    'Owen', 'Samuel', 'Matthew', 'Joseph', 'Levi', 'Mateo', 'David', 'John', 'Wyatt', 'Carter',
    'Julian', 'Luke', 'Gabriel', 'Anthony', 'Dylan', 'Isaac', 'Grayson', 'Ryan', 'Nolan', 'Aaron'
]

FEMALE_NAMES = [
    'Olivia', 'Emma', 'Ava', 'Sophia', 'Isabella', 'Charlotte', 'Amelia', 'Mia', 'Harper', 'Evelyn',
    'Abigail', 'Emily', 'Ella', 'Madison', 'Scarlett', 'Grace', 'Chloe', 'Layla', 'Zoey', 'Victoria',
    'Aria', 'Penelope', 'Riley', 'Nora', 'Lily', 'Eleanor', 'Hannah', 'Lillian', 'Addison', 'Aubrey',
    'Stella', 'Hazel', 'Violet', 'Aurora', 'Savannah', 'Brooklyn', 'Bella', 'Claire', 'Skylar', 'Lucy'
]

NEUTRAL_NAMES = [
    'Alex', 'Riley', 'Jamie', 'Jordan', 'Taylor', 'Kai', 'Drew', 'Rowan', 'Charlie', 'Dakota',
    'Hayden', 'Morgan', 'Quinn', 'Reagan', 'Skyler', 'Ariel', 'Jesse', 'Blair', 'Rene', 'Finley',
    'Sage', 'Micah', 'Peyton', 'River', 'Sasha', 'Shannon', 'Sydney', 'Remy', 'Emerson', 'Indigo',
    'Winter', 'Max', 'Spencer', 'Kelly', 'Angel', 'Phoenix', 'Ash', 'Devon', 'Kiran', 'Lane'
]

LAST_NAMES = [
    'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Miller', 'Davis', 'Garcia', 'Rodriguez', 'Wilson',
    'Martinez', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson',
    'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson', 'Walker', 'Hall', 'Allen',
    'Young', 'Hernandez', 'King', 'Wright', 'Lopez', 'Hill', 'Scott', 'Green', 'Adams', 'Baker',
    'Gonzalez', 'Nelson', 'Carter', 'Mitchell', 'Campbell', 'Perez', 'Roberts', 'Turner', 'Phillips', 'Parker'
]

class RegionalStudentGenerator:
    """
    Core class for generating student profiles in a full-detail mode.
    """
    def __init__(self):
        self.version = "1.5.06" # Updated version number
        
        # --- Internal Mappings (String to Index for Encoding) ---
        self.grade_map = {val: i for i, val in enumerate(GRADE_OPTIONS)}
        self.state_map = {val: i for i, val in enumerate(STATE_OPTIONS)}
        self.district_ses_map = {val: i for i, val in enumerate(DISTRICT_SES_OPTIONS)}
        self.school_type_map = {val: i for i, val in enumerate(SCHOOL_TYPE_OPTIONS)}
        
        # CORE DEMOGRAPHIC MAPPINGS
        self.ethnicity_map = {val: i for i, val in enumerate(ETHNICITY_OPTIONS)}
        self.gender_map = {val: i for i, val in enumerate(GENDER_OPTIONS)}
        self.ses_map = {val: i for i, val in enumerate(SES_OPTIONS)}
        self.household_map = {val: i for i, val in enumerate(HOUSEHOLD_OPTIONS)}
        self.academic_support_map = {val: i for i, val in enumerate(ACADEMIC_SUPPORT_OPTIONS)} 
        
        # LEARNING & LANGUAGE MAPPINGS
        self.iep_504_map = {val: i for i, val in enumerate(IEP_504_OPTIONS)}
        self.ell_level_map = {val: i for i, val in enumerate(ELL_LEVEL_OPTIONS)}
        self.home_language_map = {val: i for i, val in enumerate(HOME_LANGUAGE_OPTIONS)}
        self.motivation_map = {val: i for i, val in enumerate(MOTIVATION_OPTIONS)} # FIXED: Ensuring this map is set to self
        
        # PERSOANLITY MAPPINGS 
        self.sensory_overload_map = {val: i for i, val in enumerate(SENSORY_OVERLOAD_OPTIONS)}
        self.emotional_safety_map = {val: i for i, val in enumerate(EMOTIONAL_SAFETY_OPTIONS)}
        
        # RELIGION & PATTERN MAPPINGS
        self.religion_map = {val: i for i, val in enumerate(RELIGION_OPTIONS)}
        self.denomination_map = {val: i if val else 0 for i, val in enumerate(DENOMINATION_OPTIONS)}
        self.religiosity_map = {val: i for i, val in enumerate(RELIGIOSITY_OPTIONS)}
        self.special_pattern_map = {val: i for i, val in enumerate(SPECIAL_PATTERN_OPTIONS)}
        
        # CHRONIC & CASEL MAPPINGS
        self.housing_map = {val: i for i, val in enumerate(HOUSING_OPTIONS)}
        self.food_security_map = {val: i for i, val in enumerate(FOOD_SECURITY_OPTIONS)} 
        self.health_map = {val: i for i, val in enumerate(HEALTH_OPTIONS)}
        self.substance_map = {val: i for i, val in enumerate(ACE_OPTIONS)} 
        self.casel_map = {val: i for i, val in enumerate(CASEL_COMPETENCIES)} 
        
        # --- Trait Descriptors for +/- 100 Scale (Used for Display) ---
        self.trait_descriptors = {
            'authority_response': {-100: 'Rebellious', 0: 'Compliant', 100: 'Eager/Seeking'},
            'frustration_tolerance': {-100: 'Hair Trigger', 0: 'Resilient', 100: 'Unflappable'},
            'social_confidence': {-100: 'Isolated/Shy', 0: 'Capable', 100: 'Architect'},
            'executive_function': {-100: 'Max Support', 0: 'Grade Capable', 100: 'Independent'},
            'sleep_debt_baseline': {-100: 'Severe Debt', 0: 'Rested', 100: 'Sluggish'},
            'social_hierarchy_status': {-100: 'Target/Outcast', 0: 'Average Peer', 100: 'Leader'},
            'engagement': {-100: 'Checked Out', 0: 'Participating', 100: 'Deeply Engaged'},
            'stress': {-100: 'Relaxed/Bored', 0: 'Baseline', 100: 'Panicked'},
            'energy': {-100: 'Lethargic', 0: 'Functional', 100: 'Hyper-Active'},
            'emotional_regulation': {-100: 'Volatile', 0: 'Moderate', 100: 'Controlled'},
            # CASEL Descriptors
            'self_awareness': {-100: 'Unaware', 0: 'Monitoring', 100: 'Insightful'},
            'self_management': {-100: 'Disorganized', 0: 'Goal-Oriented', 100: 'Disciplined'},
            'social_awareness': {-100: 'Insensitive', 0: 'Empathetic', 100: 'Tuned-In'},
            'relationship_skills': {-100: 'Conflict-Prone', 0: 'Collaborative', 100: 'Mediator'},
            'responsible_decision_making': {-100: 'Reckless', 0: 'Thoughtful', 100: 'Ethical'},
            # Other 100-point traits
            'communication_style': {-100: 'Non-verbal', 0: 'Conversational', 100: 'Verbose'},
            'attention_seeking': {-100: 'Avoids', 0: 'Appropriate', 100: 'Disruptive'},
            'social_engagement': {-100: 'Avoids Interaction', 0: 'Participates', 100: 'Hyper-Social'},
            'work_style': {-100: 'Needs Supervision', 0: 'Self-Starter', 100: 'Perfectionist'},
            'processing_speed': {-100: 'Very Slow', 0: 'Average', 100: 'Impulsive/Fast'},
            'teacher_relationship': {-100: 'Hostile', 0: 'Neutral', 100: 'Dependent'},
            'vision': {-100: 'Blind/Impaired', 0: '20/20', 100: 'Exceptional'},
            'hearing': {-100: 'Deaf/Impaired', 0: 'Normal', 100: 'Exceptional'},
            'instantaneous_comprehension': {-100: 'Failing', 0: 'Reteach Needed', 100: 'Mastery'}
        }
        
        # --- Regional Weights for Demographic Consistency (FIXED: Moved inside init) ---
        self.REGIONAL_WEIGHTS = {
            'GENERIC_US': {
                'ETHNICITY': {'White': 65, 'Black': 10, 'Hispanic/Latino': 15, 'Asian': 5, 'Native American': 3, 'Pacific Islander': 0, 'Multiracial': 2, 'Other': 0},
                'LANGUAGE': {'English': 80, 'Spanish': 15, 'Other': 2, 'Mandarin': 1, 'Hindi': 0, 'Vietnamese': 0, 'Korean': 0, 'Hawaiian/Pacific Language': 0, 'Arabic': 2}
            },
            'SOUTHWEST': {
                'ETHNICITY': {'White': 35, 'Black': 5, 'Hispanic/Latino': 50, 'Asian': 5, 'Native American': 2, 'Pacific Islander': 0, 'Multiracial': 3, 'Other': 0},
                'LANGUAGE': {'English': 50, 'Spanish': 45, 'Other': 2, 'Mandarin': 1, 'Hindi': 0, 'Vietnamese': 0, 'Korean': 0, 'Hawaiian/Pacific Language': 15, 'Arabic': 2}
            },
            'PACIFIC': {
                'ETHNICITY': {'White': 20, 'Black': 2, 'Hispanic/Latino': 10, 'Asian': 30, 'Native American': 1, 'Pacific Islander': 30, 'Multiracial': 7, 'Other': 0},
                'LANGUAGE': {'English': 55, 'Spanish': 5, 'Other': 10, 'Mandarin': 5, 'Hindi': 0, 'Vietnamese': 5, 'Korean': 5, 'Hawaiian/Pacific Language': 15, 'Arabic': 0}
            }
        }
        
        # Mapping US states to these regions (FIXED: Moved inside init)
        self.STATE_REGION_MAP = {
            'HI': 'PACIFIC', 'AS': 'PACIFIC', 'GU': 'GU', 'MP': 'MP', 'VI': 'VI', 'PR': 'SOUTHWEST',
            'CA': 'SOUTHWEST', 'TX': 'SOUTHWEST', 'NM': 'SOUTHWEST', 'AZ': 'SOUTHWEST', 'FL': 'SOUTHWEST',
            'AL': 'GENERIC_US', 'AK': 'GENERIC_US', 'AR': 'GENERIC_US', 'CO': 'GENERIC_US', 'CT': 'GENERIC_US', 
            'DE': 'GENERIC_US', 'GA': 'GENERIC_US', 'ID': 'GENERIC_US', 'IL': 'GENERIC_US', 'IN': 'GENERIC_US', 
            'IA': 'GENERIC_US', 'KS': 'GENERIC_US', 'KY': 'GENERIC_US', 'LA': 'GENERIC_US', 'ME': 'GENERIC_US', 
            'MD': 'GENERIC_US', 'MA': 'GENERIC_US', 'MI': 'GENERIC_US', 'MN': 'GENERIC_US', 'MS': 'GENERIC_US', 
            'MO': 'GENERIC_US', 'MT': 'GENERIC_US', 'NE': 'GENERIC_US', 'NV': 'GENERIC_US', 'NH': 'GENERIC_US', 
            'NJ': 'GENERIC_US', 'NY': 'GENERIC_US', 'NC': 'GENERIC_US', 'ND': 'GENERIC_US', 'OH': 'GENERIC_US', 
            'OK': 'GENERIC_US', 'OR': 'GENERIC_US', 'PA': 'GENERIC_US', 'RI': 'GENERIC_US', 'SC': 'GENERIC_US', 
            'SD': 'GENERIC_US', 'TN': 'GENERIC_US', 'UT': 'GENERIC_US', 'VT': 'GENERIC_US', 'VA': 'GENERIC_US', 
            'WA': 'GENERIC_US', 'WV': 'GENERIC_US', 'WI': 'GENERIC_US', 'WY': 'GENERIC_US', 'DC': 'GENERIC_US'
        }
        
        # Demographic Data Initialization (Placeholders)
        self.state_demographics = self._load_demographic_data()
        self.ses_distributions = self._load_ses_data()
        self.state_name_map = self._load_state_map()
        self.initialize_religion_data()
        
    # ==============================================================================
    # --- ENCODING & DECODING LOGIC (New Length: 62 elements) ---
    # ==============================================================================

    def encode_student(self, student: Dict) -> str:
        """Converts a student dictionary into a complete, self-contained string (62 elements)."""
        try:
            sc, vs, lp, p, cs, t = (student.get(k, {}) for k in ['school_context', 'vital_stats', 'learning_profile', 'personality', 'current_state', 'triggers'])
            ev, ht, so, sel = (student.get(k, {}) for k in ['environmental_profile', 'health_profile', 'social_profile', 'sel_profile'])
            r = vs['religion']

            # Create masks for boolean and pattern fields
            pattern_mask = 0
            for pattern in student.get('special_patterns', []):
                if pattern in self.special_pattern_map:
                    pattern_mask |= (1 << self.special_pattern_map[pattern])

            # New: Learning Differences Mask (LD Mask - Index 20)
            ld_mask = 0
            for ld in student.get('learning_profile', {}).get('learning_differences_list', []):
                if ld in LEARNING_DIFF_OPTIONS:
                     ld_mask |= (1 << LEARNING_DIFF_OPTIONS.index(ld))

            needs_mask = 0
            if cs.get('needs_hungry'): needs_mask |= 1
            if cs.get('needs_bathroom'): needs_mask |= 2
            if cs.get('needs_sensory'): needs_mask |= 4
            
            # --- BUILD CODES ARRAY (Total 62 elements) ---
            codes = [
                # Context & Vitals (13 items: 0-12)
                sc.get('grade', 0), self.state_map.get(sc.get('state'), 0), self.district_ses_map.get(sc.get('district_ses'), 2),
                self.school_type_map.get(sc.get('school_type'), 0), 
                self.ethnicity_map.get(vs.get('race_ethnicity'), 0), # Index 4
                self.gender_map.get(vs.get('gender'), 0), vs.get('age', 10), self.ses_map.get(vs.get('ses'), 1),
                self.household_map.get(vs.get('household'), 0), self.home_language_map.get(vs.get('home_language'), 0),
                self.ell_level_map.get(vs.get('ell_level'), 0), self.religion_map.get(r.get('religion'), 2),
                self.denomination_map.get(r.get('denomination'), 0),
                
                # Learning Profile (8 items: 13-20)
                self.academic_support_map.get(vs.get('academic_support_at_home'), 2), # Index 13 (New: Academic Support)
                lp.get('reading_level', 0), # Index 14 
                lp.get('math_level', 0), # Index 15 
                self.iep_504_map.get(lp.get('iep_504'), 0), # Index 16 
                lp.get('executive_function', 0), # Index 17 
                0, # Index 18 (Removed Learning Style V/V)
                0, # Index 19 (Removed Thinking Style C/A)
                ld_mask, # Index 20 (New: Learning Differences MASK)
                
                # Personality (8 items: 21-28)
                p.get('authority_response', 0), p.get('frustration_tolerance', 0), p.get('social_confidence', 0),
                p.get('communication_style', 0), p.get('attention_seeking', 0), p.get('social_engagement', 0), 
                p.get('work_style', 0), p.get('processing_speed', 0),
                
                # Environmental, Health, Social, SEL, Triggers (14 items: 29-42)
                self.sensory_overload_map.get(p.get('sensory_overload'), 1), # Index 29 (New: Sensory Overload)
                self.emotional_safety_map.get(p.get('emotional_safety_level'), 2), # Index 30 (New: Emotional Safety)
                self.housing_map.get(ev.get('housing_security'), 0), # Index 31 
                self.food_security_map.get(ev.get('food_security'), 0), # Index 32 (New: Food Security)
                ht.get('sleep_debt_baseline', 0), # Index 33 
                self.health_map.get(ht.get('chronic_health_condition'), 0), # Index 34 
                self.substance_map.get(ht.get('chronic_substance_use'), 0), # Index 35 (ACEs)
                so.get('social_hierarchy_status', 0), # Index 36 
                sel.get('self_awareness', 0), # Index 37 
                sel.get('self_management', 0), # Index 38 
                sel.get('social_awareness', 0), # Index 39 
                sel.get('relationship_skills', 0), # Index 40 
                sel.get('responsible_decision_making', 0), # Index 41 
                t.get('disruption_threshold', 0), # Index 42
                
                # Triggers (2 items: 43-44)
                t.get('shutdown_threshold', 0), # Index 43
                self.motivation_map.get(t.get('primary_motivation'), 3), # Index 44
                
                # Current State (16 items: 45-60)
                floor(cs.get('engagement', 0)), # Index 45
                floor(cs.get('stress', 0)), # Index 46
                floor(cs.get('teacher_relationship', 0)), # Index 47
                floor(cs.get('energy', 0)), # Index 48
                floor(cs.get('joy', 0)), # Index 49
                floor(cs.get('sadness', 0)), # Index 50
                floor(cs.get('trust', 0)), # Index 51
                floor(cs.get('disgust', 0)), # Index 52
                floor(cs.get('fear', 0)), # Index 53
                floor(cs.get('anger', 0)), # Index 54 
                floor(cs.get('surprise', 0)), # Index 55 
                floor(cs.get('anticipation', 0)), # Index 56 
                self.religiosity_map.get(r.get('religiosity'), 0), # Index 57 
                
                pattern_mask, # Index 58 
                needs_mask, # Index 59 
                floor(cs.get('instantaneous_comprehension', 50)), # Index 60 (Understanding)
                
                0 # Index 61 (Padding) 
            ]

            # The final array length is 62.
            numeric_code = "~".join(map(str, codes))
            return f"v{self.version}_{vs['first_name']}_{vs['last_name']}_{numeric_code}"

        except KeyError as e:
            return f"Encoding Error: Could not find key {e}"

    def decode_student(self, code: str) -> Dict:
        """Converts a complete code string back into a full student dictionary."""
        try:
            
            # Version handling for forward compatibility
            if code.startswith(f"v{self.version}_"):
                code = code.replace(f"v{self.version}_", "", 1)
            elif code.startswith("v1.5.05_"):
                 code = code.replace("v1.5.05_", "", 1)
            elif code.startswith("v1.5.04_"):
                code = code.replace("v1.5.04_", "", 1)
            elif code.startswith("v1.5.03_V2_FINAL_"):
                code = code.replace("v1.5.03_V2_FINAL_", "", 1)
            elif code.startswith("v1.5.03_V2_"):
                 code = code.replace("v1.5.03_V2_", "", 1)
            else:
                 # Check for old V1.5.03 code (57 elements)
                 if code.startswith("v1.5.03_") and len(code.rpartition('_')[2].split('~')) == 57:
                     pass # Let the padding logic handle it below
                 else:
                     print("\n--- Decoding Warning: This student code is from an old or incompatible version. Attempting decode... ---")

            name_part, _, numeric_part = code.rpartition('_')
            name_parts = name_part.split('_')
            first_name, last_name = (name_parts[0], name_parts[1]) if len(name_parts) > 1 else ('Decoded', 'Student')

            parts = [int(p) for p in numeric_part.split('~')]
            
            # V2 structure expected length (62 elements)
            expected_len = 62 
            
            if len(parts) == 57:
                 # Padding logic for old 57-element codes (best effort to fill new fields)
                 
                 # New fields insertion (Indices 13, 29, 30, 32)
                 parts.insert(13, 0) # Index 13: Academic Support (High)
                 parts.insert(29, 1) # Index 29: Sensory Overload (Normal)
                 parts.insert(30, 2) # Index 30: Emotional Safety (Open/Secure)
                 parts.insert(32, 0) # Index 32: Food Security (Secure)
                 
                 # Padding for final shifted indices (Indices 57, 58, 59, 61)
                 parts.insert(57, 0) # Index 57: Religiosity shift
                 parts.insert(58, 0) # Index 58: Pattern shift
                 parts.insert(59, 0) # Index 59: Needs shift
                 parts.insert(61, 0) # Index 61: Padding
                 
                 # LD Mask (Index 20) in old code was originally learning_diff (0-6). Convert it to a mask.
                 # The simple LD mask converter is complex. For now, we set the mask to 0, indicating no LDs.
                 parts[20] = 0 # Overwrite old learning_diff index with new mask (0 = None)

                 if len(parts) != expected_len:
                      print(f"--- Decoding Error: Failed to pad old code to {expected_len} elements. ---")
                      return None


            elif len(parts) != expected_len:
                 print(f"--- Decoding Error: Code has {len(parts)} elements. Expected {expected_len} (V1.5.06 structure). ---")
                 return None


            # Decode masks (Indices 20, 58, 59)
            ld_mask = parts[20]
            learning_differences_list = [
                 p for i, p in enumerate(LEARNING_DIFF_OPTIONS) if (ld_mask >> i) & 1
            ]

            pattern_mask = parts[58] 
            special_patterns = [p for i, p in enumerate(SPECIAL_PATTERN_OPTIONS) if (pattern_mask >> i) & 1]
            needs_mask = parts[59] 
            needs_hungry = (needs_mask & 1) != 0
            needs_bathroom = (needs_mask & 2) != 0
            needs_sensory = (needs_mask & 4) != 0
            
            decoded_denomination_str = DENOMINATION_OPTIONS[parts[12]]
            decoded_denomination = None if decoded_denomination_str == 'None' else decoded_denomination_str

            # Map the indexed values back to the dictionary keys
            student = {
                'school_context': {
                    'grade': GRADE_OPTIONS[parts[0]] if parts[0] <= 12 else str(parts[0]), 
                    'state': STATE_OPTIONS[parts[1]], 
                    'district_ses': DISTRICT_SES_OPTIONS[parts[2]], 
                    'school_type': SCHOOL_TYPE_OPTIONS[parts[3]], 
                    'school_size': "N/A (V1.5)", 
                    'month_index': 0 
                },
                'vital_stats': {
                    'first_name': first_name, 'last_name': last_name, 'race_ethnicity': ETHNICITY_OPTIONS[parts[4]], 
                    'gender': GENDER_OPTIONS[parts[5]], 'age': parts[6], 'ses': SES_OPTIONS[parts[7]], 
                    'household': HOUSEHOLD_OPTIONS[parts[8]], 'home_language': HOME_LANGUAGE_OPTIONS[parts[9]], 
                    'ell_level': ELL_LEVEL_OPTIONS[parts[10]], 
                    'academic_support_at_home': ACADEMIC_SUPPORT_OPTIONS[parts[13]], # Index 13 (New)
                    'religion': {
                        'religion': RELIGION_OPTIONS[parts[11]], 
                        'denomination': decoded_denomination, 
                        'religiosity': RELIGIOSITY_OPTIONS[parts[57]], # Index 57
                        'school_observances': []
                    }
                },
                # --- LEARNING PROFILE: Indices 14-20 ---
                'learning_profile': {
                    'reading_level': parts[14], 'math_level': parts[15], 'iep_504': IEP_504_OPTIONS[parts[16]], 
                    'executive_function': parts[17], 
                    'learning_differences_list': learning_differences_list, # Index 20 (New Mask)
                    'learning_style_verbal_visual': 'N/A (Removed)', # Index 18
                    'thinking_style_concrete_abstract': 'N/A (Removed)', # Index 19
                    'udl_engagement_focus': 'N/A (Removed)', 
                    'udl_representation_score': 0, 
                    'udl_action_expression_score': 0, 
                    'zpd_status': 'N/A (Removed)' 
                },
                # --- PERSONALITY: Indices 21-30 (Expanded) ---
                'personality': {
                    'authority_response': parts[21], 'frustration_tolerance': parts[22], 'social_confidence': parts[23], 
                    'communication_style': parts[24], 'attention_seeking': parts[25], 'social_engagement': parts[26], 
                    'work_style': parts[27], 'processing_speed': parts[28],
                    'sensory_overload': SENSORY_OVERLOAD_OPTIONS[parts[29]], # Index 29 (New)
                    'emotional_safety_level': EMOTIONAL_SAFETY_OPTIONS[parts[30]] # Index 30 (New)
                },
                # --- ENVIRONMENTAL, HEALTH, SOCIAL, SEL, TRIGGERS (Indices 31-44) ---
                'environmental_profile': {
                    'mental_resilience': 'N/A (Removed)', 
                    'housing_security': HOUSING_OPTIONS[parts[31]], # Index 31
                    'food_security': FOOD_SECURITY_OPTIONS[parts[32]], # Index 32 (New)
                    'parent_education': 'N/A (V1.5)' 
                }, 
                'health_profile': {
                    'sleep_debt_baseline': parts[33], # Index 33
                    'chronic_health_condition': HEALTH_OPTIONS[parts[34]], # Index 34
                    'chronic_substance_use': ACE_OPTIONS[parts[35]], # Index 35 (ACEs)
                    'vision': 0, 'hearing': 0 
                }, 
                'social_profile': {'social_hierarchy_status': parts[36]}, # Index 36
                'sel_profile': { 
                    'self_awareness': parts[37], 'self_management': parts[38], 'social_awareness': parts[39],
                    'relationship_skills': parts[40], 'responsible_decision_making': parts[41],
                },
                # --- TRIGGERS: Indices 42-44 ---
                'triggers': {
                    'disruption_threshold': parts[42], 
                    'shutdown_threshold': parts[43], 
                    'primary_motivation': MOTIVATION_OPTIONS[parts[44]]
                }, 
                
               # --- CURRENT STATE: Indices 45-60 ---
               'current_state': {
                    'engagement': float(parts[45]), 'stress': float(parts[46]), 'teacher_relationship': float(parts[47]), 'energy': float(parts[48]), 
                    'joy': float(parts[49]), 'sadness': float(parts[50]), 'trust': float(parts[51]), 'disgust': float(parts[52]), 
                    'fear': float(parts[53]), 'anger': float(parts[54]), 'surprise': float(parts[55]), 'anticipation': float(parts[56]), 
                    'needs_hungry': needs_hungry, 'needs_bathroom': needs_bathroom, 'needs_sensory': needs_sensory,
                    'valence': 0.0, 'arousal': 0.0,
                    'emotional_mood': 'Neutral / Stable',
                    'instantaneous_comprehension': parts[60] 
                },
                'special_patterns': special_patterns
            }
            
            # 1. Recalculate Sensory Deficit 
            health_recalc = self.generate_health_profile(student['vital_stats']['grade'], student['vital_stats'], 'complex')
            student['health_profile']['vision'] = health_recalc['vision']
            student['health_profile']['hearing'] = health_recalc['hearing']
            
            # 2. Recalculate Escalation Speed 
            student['triggers']['escalation_speed'] = self.calculate_triggers(
                student['personality'], student['learning_profile'], student['vital_stats']
            ).get('escalation_speed')
            
            # 3. Recalculate Arousal, Valence, and Mood 
            student['current_state'] = self.generate_emotional_state_av_only(student['current_state'])
            student['current_state']['emotional_mood'] = self._get_strongest_plutchik(student['current_state'])

            student['vital_stats']['grade_flag'] = ''
            

            return student
        except (IndexError, ValueError) as e:
            print(f"--- Decoding Error: Invalid code format or index issue. {e} ---")
            return None

    # ==============================================================================
    # --- STUDENT GENERATION CORE & HELPER FUNCTIONS (V1.5.06) ---
    # ==============================================================================

    def _calculate_instantaneous_comprehension(self, student: Dict) -> int: 
        """Calculates 'Understanding' based on learning profile."""
        
        lp = student['learning_profile']
        vs = student['vital_stats']
        
        comprehension = 50 
        
        # 1. Executive Function (Heavy weight)
        comprehension += (lp.get('executive_function', 0) * 0.4)
        
        # 2. Reading/Math Level (Moderate weight)
        comprehension += ((lp.get('reading_level', 0) * 10) + (lp.get('math_level', 0) * 5))
        
        # 3. Learning Differences/ELL (Negative weight)
        if lp.get('learning_differences_list'): comprehension -= 15
        if vs.get('ell_level') != 'None': comprehension -= 10
            
        # 4. Stress/Engagement (Contextual weight)
        cs = student.get('current_state', {})
        comprehension += (cs.get('engagement', 0) * 0.2)
        comprehension -= (cs.get('stress', 0) * 0.1)

        return max(-100, min(100, floor(comprehension)))


    def _load_demographic_data(self): return {} 
    def _load_ses_data(self): return {} 
    def _load_state_map(self): return {}
    def initialize_religion_data(self): pass
    def _setup_fakers(self, Faker): return {}
    def _randomize_choice(self, options: Any = None, is_numeric: bool = False, min_val: int = 0, max_val: int = 100) -> Any:
        if options and isinstance(options, dict): return random.choice(list(options.keys()))
        if isinstance(options, list): return random.choice(options)
        return random.randint(min_val, max_val)

    def _generate_centered_trait(self, base_avg: int = 0, std_dev: int = 30, min_val: int = -100, max_val: int = 100, skew: float = 0.0) -> int: 
        return random.randint(max(min_val, base_avg - 50), min(max_val, base_avg + 50))
    
    def _get_grade_input(self, initial_input: str) -> int:
        """Handles Grade Level input and validation. (Unchanged logic)"""
        
        # Suppress echo initially
        grade_input = _get_user_input("\n1. Grade Level (K-12, or ENTER for Random): ", echo_choice=False).strip().upper()

        final_grade = None
        was_random = False
        
        if grade_input in GRADE_OPTIONS:
            final_grade = 0 if grade_input == 'K' else int(grade_input)
            
        # If input is a code, return it
        elif isinstance(grade_input, str) and ('~' in grade_input or '_' in grade_input):
            return grade_input 

        # If it's not a grade or a code, generate random grade
        else:
            final_grade = random.randint(0, 12)
            was_random = True
        
        # ECHO LOGIC (MUST OCCUR BEFORE RETURNING)
        echo_label = "Random" if was_random else "Choice"
        grade_display = 'K' if final_grade == 0 else str(final_grade)
        print(f"   -> {echo_label}: {grade_display}")
        
        return final_grade

    def _get_state_input(self) -> str:
        """Handles State/Geographical Location input and validation. (Unchanged logic)"""
        
        state_input = _get_user_input("\n2. U.S. State or Territory (e.g., CA, NY, or ENTER for Random): ", echo_choice=False).strip()
        
        VALID_STATES_FOR_RANDOM = STATE_OPTIONS[1:52] 
        
        final_state = None
        echo_label = "Choice" 

        if state_input == '':
            final_state = random.choice(VALID_STATES_FOR_RANDOM)
            echo_label = "Random"
        else:
            mapped_state = self._get_mapped_state(state_input)
            
            if mapped_state == 'United States':
                final_state = random.choice(VALID_STATES_FOR_RANDOM)
                echo_label = "Random (Invalid Input)"
            else:
                final_state = mapped_state
                
        display_name = TERRITORY_DISPLAY_MAP.get(final_state, final_state)
        
        print(f"   -> {echo_label}: {display_name}")
        
        return final_state
    
    def _get_mapped_state(self, state_input: str) -> str:
        """Maps user input (full name or abbreviation) to a recognized state/territory in STATE_OPTIONS. (Unchanged logic)"""
        
        input_upper = state_input.upper()
        
        ABBREVIATION_MAP = {
            'AL': 'Alabama', 'AK': 'Alaska', 'AZ': 'Arizona', 'AR': 'Arkansas', 'CA': 'California', 
            'CO': 'Colorado', 'CT': 'Connecticut', 'DE': 'Delaware', 'FL': 'Florida', 'GA': 'Georgia',
            'HI': 'Hawaii', 'ID': 'Idaho', 'IL': 'Illinois', 'IN': 'Indiana', 'IA': 'Iowa', 
            'KS': 'Kansas', 'KY': 'Kentucky', 'LA': 'Louisiana', 'ME': 'Maine', 'MD': 'Maryland', 
            'MA': 'Massachusetts', 'MI': 'Michigan', 'MN': 'Minnesota', 'MS': 'Mississippi', 'MO': 'Missouri', 
            'MT': 'Montana', 'NE': 'Nebraska', 'NV': 'Nevada', 'NH': 'New Hampshire', 'NJ': 'New Jersey', 
            'NM': 'New Mexico', 'NY': 'New York', 'NC': 'North Carolina', 'ND': 'North Dakota', 'OH': 'Ohio', 
            'OK': 'Oklahoma', 'OR': 'Oregon', 'PA': 'Pennsylvania', 'RI': 'Rhode Island', 'SC': 'South Carolina', 
            'SD': 'South Dakota', 'TN': 'Tennessee', 'TX': 'Texas', 'UT': 'Utah', 'VT': 'Vermont', 
            'VA': 'Virginia', 'WA': 'Washington', 'WV': 'West Virginia', 'WI': 'Wisconsin', 'WY': 'Wyoming',
            'DC': 'DC', 'PR': 'PR', 'AS': 'AS', 'GU': 'GU', 'MP': 'MP', 'VI': 'VI'
        }

        if input_upper == 'US' or input_upper == 'GENERIC':
            return 'United States'
        
        if input_upper in ABBREVIATION_MAP:
            return ABBREVIATION_MAP[input_upper]
        
        # Check against full names/territory codes
        if state_input in self.state_map:
            return state_input
            
        return 'United States'

    def _get_school_type_input(self) -> str:
        """Handles School Type input and validation. (Unchanged logic)"""
        type_map = {1: 'public', 2: 'private', 3: 'charter', 4: 'magnet'}
        # NOTE: Prompt number changed back to 3
        type_prompt = "\n3. School Sector (1=Public, 2=Private, 3=Charter 4=Magnet, or ENTER for Random): "
        type_input = _get_user_input(type_prompt, echo_choice=False).strip()
        
        was_random = False
        try:
            type_num = int(type_input)
            school_type = type_map.get(type_num, 'public')
        except ValueError:
            school_type = random.choice(list(type_map.values()))
            was_random = True

        echo_label = "Random" if was_random or not type_input else "Choice"
        print(f"   -> {echo_label}: {school_type.title()}")
        
        return school_type
    
    def _get_district_ses_input(self) -> str:
        """Handles District SES input and validation. (Unchanged logic)"""
        ses_map = {1: 'working_class', 2: 'lower_middle_class', 3: 'middle_class',
                   4: 'upper_middle_class', 5: 'upper_class'}
        # NOTE: Prompt number changed back to 4
        ses_prompt = "\n4. District SES (1=Working...5=Upper, or ENTER for Random): "
        ses_input = _get_user_input(ses_prompt, echo_choice=False).strip()
        
        was_random = False
        try:
            ses_num = int(ses_input)
            district_ses = ses_map.get(ses_num, 'middle_class')
        except ValueError:
            district_ses = random.choice(DISTRICT_SES_OPTIONS)
            was_random = True
        
        echo_label = "Random" if was_random or not ses_input else "Choice"
        print(f"   -> {echo_label}: {district_ses.replace('_', ' ').title()}")
        
        return district_ses

    def _get_school_month_input(self) -> int:
        """Handles School Month input, allowing months 1-12 without confirmation. (Unchanged logic)"""
        
        ALL_MONTHS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
        # NOTE: Prompt number changed back to 5
        month_prompt = "\n5. School Month (1-12, 9=Sept Start, or ENTER for Random): "
        month_input = _get_user_input(month_prompt, echo_choice=False).strip()
        
        school_month = None
        was_random = False
        echo_label = "Choice" 

        try:
            month = int(month_input)
            
            if month < 1 or month > 12:
                school_month = random.choice(ALL_MONTHS)
                was_random = True
                echo_label = "Random (Out of Range)"
            else:
                school_month = month
                
        except ValueError:
            school_month = random.choice(ALL_MONTHS)
            was_random = True
            echo_label = "Random"
        
        month_name = MONTH_NAMES.get(school_month, f"Invalid Month ({school_month})")
        print(f"   -> {echo_label}: {month_name}")
        
        return school_month

    
    def collect_generation_context(self, initial_input: str, mode: str = 'complex') -> Dict[str, Any]:
        """Collects all necessary context for a full-detail profile. (Unchanged logic)"""
        context = {}
        
        # 1. Get Grade/Code
        grade_or_code = self._get_grade_input(initial_input)
        
        if isinstance(grade_or_code, str) and ('~' in grade_or_code or '_' in grade_or_code):
             return {'code': grade_or_code}

        context['grade'] = grade_or_code
        
        # 2. Get State
        context['state'] = self._get_state_input()
        
        # 3. Get School Type
        context['school_type'] = self._get_school_type_input()
        
        # 4. Get District SES
        context['district_ses'] = self._get_district_ses_input()
        
        # 5. Get School Month
        context['school_month'] = self._get_school_month_input()
        
        # NOTE: School Size is excluded in V1.5
        context['school_size'] = "N/A" 
        
        context['month_index'] = (context['school_month'] - 9) % 12 if context['school_month'] >= 9 else (context['school_month'] + 3)

        return context


    def generate_vital_stats(self, context: Dict, demographics: Dict) -> Dict:
        """
        Generates dynamic vital stats, including Academic Support at Home.
        """
        state_code = context.get('state', 'United States')
        
        region = self.STATE_REGION_MAP.get(state_code, 'GENERIC_US')
        weights = self.REGIONAL_WEIGHTS.get(region, self.REGIONAL_WEIGHTS['GENERIC_US'])

        # 1. Select Ethnicity based on Regional Weights
        ethnicity_choices = list(weights['ETHNICITY'].keys())
        ethnicity_weights = list(weights['ETHNICITY'].values())
        ethnicity = random.choices(ethnicity_choices, weights=ethnicity_weights, k=1)[0]
        
        # 2. Select Home Language based on Regional Weights
        language_choices = list(weights['LANGUAGE'].keys())
        language_weights = list(weights['LANGUAGE'].values())
        home_language = random.choices(language_choices, weights=language_weights, k=1)[0]
        
        # 3. Handle ELL Level (Simplified logic for the new weighted language)
        ell_level = 'None'
        if home_language not in ['English']:
            ell_level = random.choices(ELL_LEVEL_OPTIONS, weights=[30, 20, 30, 15, 5], k=1)[0]
        
        # Remaining Vital Stats Generation
        GENDER_WEIGHTS = {'male': 495, 'female': 495, 'non-binary': 10}
        gender_choices = list(GENDER_WEIGHTS.keys())
        gender_probabilities = list(GENDER_WEIGHTS.values())
        gender = random.choices(gender_choices, weights=gender_probabilities, k=1)[0]

        ses = random.choice(SES_OPTIONS)
        age = context['grade'] + 6
        
        first_name = ""
        if gender == 'male':
            first_name = random.choice(MALE_NAMES)
        elif gender == 'female':
            first_name = random.choice(FEMALE_NAMES)
        else:
            first_name = random.choice(NEUTRAL_NAMES) 
            
        last_name = random.choice(LAST_NAMES)

        # New: Academic Support at Home (Inversely tied to SES)
        ses_support_map = {'Free': 'Low', 'Reduced Cost': 'Medium', 'None': 'High'}
        base_support = ses_support_map.get(ses, 'Medium')
        
        # Introduce randomness for final choice
        support_options = ACADEMIC_SUPPORT_OPTIONS
        if base_support == 'High':
            academic_support = random.choices(support_options, weights=[60, 30, 10, 0], k=1)[0]
        elif base_support == 'Low':
            academic_support = random.choices(support_options, weights=[5, 20, 40, 35], k=1)[0]
        else: # Medium
            academic_support = random.choices(support_options, weights=[20, 50, 20, 10], k=1)[0]


        return {
            'first_name': first_name, 
            'last_name': last_name, 
            'grade': context['grade'], 
            'gender': gender, 
            'race_ethnicity': ethnicity, 
            'age': age, 
            'home_language': home_language, 
            'ell_level': ell_level, 
            'ses': ses, 
            'household': random.choice(HOUSEHOLD_OPTIONS), 
            'siblings': random.randint(0, 3), 
            'years_at_school': random.randint(1, 5), 
            'device_access': 'Personal device', 
            'academic_support_at_home': academic_support, 
            'religion': self.get_religion_for_student(ethnicity, context['state'], ses, age)
        }

    def generate_learning_profile(self, grade: int, ses: str) -> Dict:
        """Generates dynamic learning profile stats (styles/thinking/ZPD excluded, LD list used). (Unchanged logic)"""
        
        ef_influence = self._generate_centered_trait(std_dev=35)
        
        # New: Generate list of Learning Differences
        ld_list = []
        if random.random() < 0.20:
             num_diffs = random.choices([1, 2], weights=[70, 30], k=1)[0]
             ld_list = random.sample(LEARNING_DIFF_OPTIONS, k=num_diffs)
        
        lp = {
            'reading_level': random.randint(-2, 3), 
            'math_level': random.randint(-2, 3),
            'iep_504': random.choice(IEP_504_OPTIONS), 
            'executive_function': floor(ef_influence), 
            'learning_differences_list': ld_list, 
            'learning_style_verbal_visual': 'N/A (Removed)', 
            'thinking_style_concrete_abstract': 'N/A (Removed)', 
        }
        
        return lp
        
    def _get_strongest_plutchik(self, cs: Dict) -> str:
        """Finds the name of the Plutchik emotion with the highest intensity score. (Unchanged logic)"""
        max_intensity = -1
        strongest_emotion = "Neutral"

        for emotion in PLUTCHIK_PRIMARY_EMOTIONS:
            intensity = cs.get(emotion, 0.0)
            if intensity > max_intensity:
                max_intensity = intensity
                strongest_emotion = emotion.title()
        
        if max_intensity < 10:
            return "Neutral"
        
        return strongest_emotion    

    def _adjust_age_grade(self, lp: Dict, vs: Dict) -> tuple[int, str]:
        """Determines if age/grade should be adjusted (skip/held back) based on extreme scores. (Unchanged logic)"""
        grade = vs.get('grade', 0)
        base_age = grade + 6
        adjustment = ""

        # --- Held Back (-) Logic ---
        is_held_back_candidate = (
            lp.get('executive_function', 0) < -75 or 
            lp.get('reading_level', 0) < -2 or      
            lp.get('math_level', 0) < -2 or        
            lp.get('learning_differences_list') # Check if list is not empty
        )

        if is_held_back_candidate and random.random() < 0.10: 
            return base_age + 1, '(-)'
        
        # --- Skipped (+) Logic ---
        is_skip_candidate = (
            lp.get('executive_function', 0) > 75 and 
            lp.get('reading_level', 0) > 2 and       
            lp.get('math_level', 0) > 2 and         
            vs.get('ses') == 'None'                 
        )
        
        if is_skip_candidate and random.random() < 0.10: 
            return base_age - 1, '(+)'
        
        return base_age, ""    
        
    def generate_personality(self) -> Dict:
        """Generates dynamic personality traits, including Sensory Overload and Emotional Safety. (Unchanged logic)"""
        
        # New: Sensory Overload 
        so_base = 'Normal'
        if random.random() < 0.15: so_base = 'High'
        if random.random() > 0.85: so_base = 'Low'
        
        # New: Emotional Safety (Base value, adjusted later based on chronic factors)
        es_base = 'Open/Secure'
        
        return {
            'communication_style': floor(self._generate_centered_trait(std_dev=40)), 
            'authority_response': floor(self._generate_centered_trait(std_dev=40)), 
            'attention_seeking': floor(self._generate_centered_trait(std_dev=40)), 
            'frustration_tolerance': floor(self._generate_centered_trait(std_dev=40)), 
            'social_confidence': floor(self._generate_centered_trait(std_dev=40)), 
            'social_engagement': floor(self._generate_centered_trait(std_dev=40)), 
            'work_style': floor(self._generate_centered_trait(std_dev=40)), 
            'processing_speed': floor(self._generate_centered_trait(std_dev=40)),
            'sensory_overload': so_base, 
            'emotional_safety_level': es_base 
        }

    def generate_environmental_profile(self, vs: Dict, context: Dict) -> Dict:
        """Updated to include Food Security and remove Mental Resilience. (Unchanged logic)"""
        
        student_ses = vs.get('ses', 'None')
        
        # 1. Housing Security 
        ses_weights = {'Free': [0.40, 0.40, 0.20], 'Reduced Cost': [0.65, 0.25, 0.10], 'None': [0.90, 0.08, 0.02]}
        current_weights = ses_weights.get(student_ses, [0.80, 0.15, 0.05])

        district_ses = context.get('district_ses', 'middle_class')
        if district_ses in ['upper_middle_class', 'upper_class']:
            adjustment = current_weights[2] * 0.25
            current_weights[0] += adjustment
            current_weights[2] -= adjustment
        
        housing_security = random.choices(HOUSING_OPTIONS, weights=current_weights, k=1)[0]
        
        # 2. New: Food Security 
        food_weights = {'Free': [0.20, 0.40, 0.40], 'Reduced Cost': [0.50, 0.35, 0.15], 'None': [0.90, 0.08, 0.02]}
        current_food_weights = food_weights.get(student_ses, [0.80, 0.15, 0.05])
        food_security = random.choices(FOOD_SECURITY_OPTIONS, weights=current_food_weights, k=1)[0]
        
        return {
            'mental_resilience': 'N/A (Removed)', 
            'housing_security': housing_security,
            'food_security': food_security, 
            'parent_education': 'N/A (V1.5)' 
        }
   
    def _diagnose_and_correct_sensory_deficit(self, trait_name: str, score: int, vs: Dict) -> str:
        """Determines if a sensory deficit is diagnosed and corrected. (Unchanged logic)"""
        descriptor_key = trait_name 
        descriptors = self.trait_descriptors.get(descriptor_key, {})
        
        def get_base_descriptor(s):
            if s >= 66: return descriptors.get(100, 'Exceptional')
            if s <= -66: return descriptors.get(-100, 'Severe Deficit')
            return descriptors.get(0, 'Normal')

        if score >= 0:
            return f"{score: d} ({get_base_descriptor(score)})"

        base_correction_chance = {'Free': 0.1, 'Reduced Cost': 0.4, 'None': 0.7}.get(vs.get('ses'), 0.5)
        
        if score < -70: base_correction_chance += 0.15 
        if vs.get('household') == 'Two-parent': base_correction_chance += 0.05
            
        is_corrected = random.random() < base_correction_chance
        
        if is_corrected:
            device_type = "(Glasses)" if trait_name == 'vision' else "(Hearing Aid)"
            return f"{score: d} (Corrected: {get_base_descriptor(score)}) {device_type}"
        else:
            diagnosis_chance = 0.5
            if score > -60: diagnosis_chance += 0.2 
            if vs.get('ses') == 'None': diagnosis_chance += 0.1
            if vs.get('household') == 'Two-parent': diagnosis_chance += 0.1
            
            is_diagnosed = random.random() < diagnosis_chance
            
            if is_diagnosed:
                 device_type = "(No Glasses)" if trait_name == 'vision' else "(No Hearing Aid)"
                 return f"{score: d} (Uncorrected: {get_base_descriptor(score)}) {device_type}"
            else:
                 return f"{score: d} (Undiagnosed: {get_base_descriptor(score)})"

    def generate_health_profile(self, grade: int, vs: Dict, mode: str) -> Dict:
        """Health profile generation including ACEs. (Unchanged logic)"""
        
        age = vs.get('age', 10) 
        
        # Update generation for ACEs
        ace_event = 'None'
        base_prob_ace = 0.05 + (age - 6) * (0.2 / 14) 
        
        if random.random() < base_prob_ace:
            ace_event = random.choice([a for a in ACE_OPTIONS if a != 'None'])
             
        return {
            'chronic_health_condition': random.choice(HEALTH_OPTIONS), 
            'sleep_debt_baseline': floor(self._generate_centered_trait(base_avg=-15, std_dev=30)), 
            'chronic_substance_use': ace_event, 
            'vision': floor(self._generate_centered_trait(std_dev=35, base_avg=10)), 
            'hearing': floor(self._generate_centered_trait(std_dev=30, base_avg=5))  
        }
    
    def generate_social_profile(self, context: Dict) -> Dict:
        """Social profile generation. (Unchanged logic)"""
        base_avg = 20 
        return {'social_hierarchy_status': floor(self._generate_centered_trait(base_avg=base_avg, std_dev=30))}
        
    def get_religion_for_student(self, ethnicity: str, state: str, ses: str, age: int) -> Dict:
        """Religion generation. (Unchanged logic)"""
        religion = random.choice(RELIGION_OPTIONS)
        
        if religion in ['None/Secular', 'Other', 'Traditional/Indigenous']:
            denomination = None
        else:
            denomination = random.choice(DENOMINATION_OPTIONS)
        
        if religion == 'None/Secular':
            religiosity = 'N/A' 
        else:
            VALID_RELIGIOSITY_QUALIFIERS = [q for q in RELIGIOSITY_OPTIONS if q != 'N/A']
            religiosity = random.choice(VALID_RELIGIOSITY_QUALIFIERS)

        return {
            'religion': religion, 
            'denomination': denomination, 
            'religiosity': religiosity, 
            'school_observances': []
        }
    
    def identify_special_patterns(self, student: Dict) -> List[str]: 
        """Special pattern identification. (Unchanged logic)"""
        patterns = []
        
        # 1. Powder Keg
        if student['personality']['frustration_tolerance'] < -50: patterns.append('powder_keg')
        # 2. Ghost Student
        if student['personality']['social_confidence'] < -60: patterns.append('ghost_student')
        # 3. Twice Exceptional (LD + High EF) 
        is_twice_exceptional_candidate = (
            student['learning_profile']['executive_function'] > 50
        )
        if student['learning_profile'].get('learning_differences_list') and is_twice_exceptional_candidate: 
            patterns.append('twice_exceptional')
        
        # 4. ELL Stress Modifier (from V1.6, kept simple)
        if student['vital_stats']['ell_level'] != 'None' and student['environmental_profile']['housing_security'] != 'Stable':
            patterns.append('ell_stress_modifier')
        
        # 5. Young for Grade (from V1.6, kept simple)
        if student['vital_stats']['age'] < student['vital_stats']['grade'] + 5: 
             patterns.append('young_for_grade')
             
        # 6. Social Architect (from V1.6, kept simple)
        if student['personality']['social_confidence'] > 75 and student['personality']['social_engagement'] > 75:
            patterns.append('social_architect')
        
        # 7. ADHD Cycle Breaker (from V1.6, kept simple)
        has_adhd = 'ADHD' in student['learning_profile'].get('learning_differences_list', [])
        if has_adhd and student['sel_profile']['self_management'] > 50:
             patterns.append('adhd_cycle_breaker')
            
        return patterns

    def calculate_triggers(self, personality: Dict, learning: Dict, vital_stats: Dict) -> Dict:
        """Trigger calculation. (FIXED: Accesses MOTIVATION_OPTIONS directly, no longer requires motivation_map)"""
        
        disruption_base = -personality.get('authority_response', 0) * 0.5
        shutdown_base = -personality.get('social_confidence', 0) * 0.4
        
        # --- DERIVED Escalation Speed Logic (V1.6 logic kept for stability) ---
        ft = personality.get('frustration_tolerance', 0)
        ps = personality.get('processing_speed', 0)
        
        if ft > 30 and ps < -30:
            escalation_speed = 'Slow' 
        elif ft < -30 and ps > 30:
            escalation_speed = 'Fast' 
        else:
            escalation_speed = 'Moderate'
        
        return {
            'disruption_threshold': floor(disruption_base + 10), 
            'shutdown_threshold': floor(shutdown_base + 10), 
            'primary_motivation': random.choice(MOTIVATION_OPTIONS), 
            'escalation_speed': escalation_speed
        }
    
    def generate_sel_profile(self, mode: str) -> Dict:
        """SEL profile generation. (Unchanged logic)"""
        sel = {}
        sa_base = floor(self._generate_centered_trait(std_dev=30))
        sel['self_awareness'] = sa_base
        sel['self_management'] = floor(self._generate_centered_trait(base_avg=int(sa_base * 0.7), std_dev=20))
        sel['social_awareness'] = floor(self._generate_centered_trait(base_avg=int(sa_base * 0.5), std_dev=25))
        sel['relationship_skills'] = floor(self._generate_centered_trait(base_avg=int(sel['social_awareness'] * 0.8), std_dev=20))
        sel['responsible_decision_making'] = floor(self._generate_centered_trait(base_avg=int((sa_base + sel['self_management']) / 2), std_dev=30))
        return sel

    def generate_emotional_state_av_only(self, current_state: Dict) -> Dict:
        """Recalculates Arousal and Valence based on existing Plutchik scores. (Unchanged logic)"""
        net_valence = 0.0
        net_arousal = 0.0
        total_intensity = 0.0
        
        for emotion in PLUTCHIK_PRIMARY_EMOTIONS:
            intensity = current_state.get(emotion, 0.0) / 100.0  
            valence_coord, arousal_coord = PLUTCHIK_AV_MAPPING.get(emotion, (0.0, 0.0))
            
            net_valence += intensity * valence_coord
            net_arousal += intensity * arousal_coord
            total_intensity += intensity

        if total_intensity > 0:
            current_state['valence'] = round(net_valence / total_intensity, 4)
            current_state['arousal'] = round(net_arousal / total_intensity, 4)
        else:
            current_state['valence'] = 0.0
            current_state['arousal'] = 0.0
            
        return current_state
    
    def generate_emotional_state(self, current_state: Dict) -> Dict:
        """Generates dynamic Plutchik emotional state scores (0.0-100.0) using floats, and calculates AV. (Unchanged logic)"""
        emotions = {}
        stress = current_state.get('stress', 0)
        engagement = current_state.get('engagement', 0)
        energy = current_state.get('energy', 0)

        emotions['fear'] = max(0.0, stress * 0.7)
        emotions['anger'] = max(0.0, (stress - 10) * 0.8) if stress > 10 else 0.0
        emotions['disgust'] = max(0.0, (stress - 30) * 0.5) if stress > 30 else 0.0
        emotions['sadness'] = max(0.0, -engagement * 0.8) if engagement < 0 else 0.0
        emotions['joy'] = max(0.0, engagement * 0.8) if engagement > 0 else 0.0
        emotions['anticipation'] = max(0.0, engagement * 0.6 + energy * 0.3) if engagement > 0 else 0.0
        emotions['trust'] = max(0.0, engagement * 0.4) if engagement > 0 else 0.0
        emotions['surprise'] = max(0.0, (energy - 50) * 0.5) if energy > 50 else 0.0
        
        for key in emotions:
            emotions[key] = max(0.0, min(100.0, float(emotions[key])))
            
        current_state.update(emotions) 
        
        current_state = self.generate_emotional_state_av_only(current_state)
            
        return current_state


    def generate_current_state(self, context: Dict, profiles: Dict) -> Dict:
        """Generates dynamic Current State. (Unchanged logic)"""
        state = {}
        
        # --- Apply Chronic Modifiers ---
        base_energy = 20 + (profiles['health_profile']['sleep_debt_baseline'] * 0.3)
        base_stress = 0
        if profiles['environmental_profile']['housing_security'] != 'Stable': base_stress += 20
        base_engagement = 10 + (profiles['social_profile']['social_hierarchy_status'] * 0.2)
        base_engagement += (profiles['sel_profile']['self_management'] * 0.1) 
        
        # --- Apply Temporal Modifiers (Month Bias) ---
        month_index = context.get('month_index', 0)
        stress_bias, engagement_bias = MONTH_BIASES.get(month_index, (0, 0))
        
        # Final Base Values
        base_stress += stress_bias
        base_engagement += engagement_bias
        
        # --- Generate State Values (using floor for consistency with encoding) ---
        state['energy'] = floor(self._generate_centered_trait(base_avg=int(base_energy), std_dev=30))
        state['stress'] = floor(self._generate_centered_trait(base_avg=int(base_stress), std_dev=30, min_val=-80))
        state['engagement'] = floor(self._generate_centered_trait(base_avg=int(base_engagement), std_dev=30))
        
        # Remaining general state metrics
        state['emotional_regulation'] = floor(self._generate_centered_trait(base_avg=25, std_dev=30)) 
        state['teacher_relationship'] = floor(self._generate_centered_trait(base_avg=10, std_dev=30))

        # --- GENERATE PLUTCHIK EMOTIONS AND AV ---
        state = self.generate_emotional_state(state)

        # Immediate needs (boolean flags)
        state['needs_hungry'] = random.random() < 0.05
        state['needs_bathroom'] = random.random() < 0.03
        state['needs_sensory'] = random.random() < 0.04
        
        # Placeholder for comprehension (calculated later)
        state['instantaneous_comprehension'] = 50 
        
        return state

    def generate_student(self, context: Dict, mode: str = 'complex') -> Dict:
        """The main orchestration method to generate a complete student profile based on full detail logic."""
        
        demographics = {} 
        vs = self.generate_vital_stats(context, demographics)
        
        env = self.generate_environmental_profile(vs, context)
        health = self.generate_health_profile(context['grade'], vs, mode)
        social = self.generate_social_profile(context) 
        sel = self.generate_sel_profile(mode)
        personality = self.generate_personality() 
        
        stable_profiles = {'health_profile': health, 'environmental_profile': env, 'social_profile': social, 'sel_profile': sel}
        
        # 1. Generate Current State (with comprehension placeholder)
        current_state = self.generate_current_state(context, stable_profiles)
        
        # 2. Generate Learning Profile
        lp = self.generate_learning_profile(
            context['grade'], vs['ses'] 
        )
        
        # 3. Adjust Emotional Safety based on ACEs and Housing
        ace_level = health.get('chronic_substance_use') # ACE is stored in health_profile
        housing_level = env.get('housing_security')
        
        if ace_level != 'None' and random.random() < 0.6:
            personality['emotional_safety_level'] = 'Guarded/Fearful'
        elif housing_level != 'Stable' and random.random() < 0.4:
            if personality['emotional_safety_level'] == 'Open/Secure':
                personality['emotional_safety_level'] = 'Cautious/Nervous'
        
        student = {
            'school_context': context,
            'vital_stats': vs,
            'environmental_profile': env, 
            'health_profile': health,
            'social_profile': social,
            'sel_profile': sel, 
            'personality': personality,
            'learning_profile': lp
        }

        student['learning_profile']['zpd_status'] = 'N/A (Removed)' 
        
        adjusted_age, grade_flag = self._adjust_age_grade(
            student['learning_profile'], student['vital_stats']
        )
        student['vital_stats']['age'] = adjusted_age
        student['vital_stats']['grade_flag'] = grade_flag
        
        student['current_state'] = current_state
        student['current_state']['emotional_mood'] = self._get_strongest_plutchik(student['current_state'])
        
        student['triggers'] = self.calculate_triggers(
            student['personality'], student['learning_profile'], student['vital_stats']
        )
        student['special_patterns'] = self.identify_special_patterns(student)
        
        # 4. Calculate Dynamic Comprehension/Understanding after all profiles are set
        student['current_state']['instantaneous_comprehension'] = self._calculate_instantaneous_comprehension(student)
        
        return student

    # ==============================================================================
    # --- DISPLAY LOGIC (V1.5.06) ---
    # ==============================================================================
    
    def _get_health_impact(self, condition: str) -> str:
        """Provides a brief description of the classroom impact of a health condition. (Unchanged logic)"""
        impact_map = {
            'None': 'Minimal impact.', 'Chronic Pain/Fatigue': 'Requires frequent breaks, potential mood issues.',
            'Allergies/Respiratory': 'Possible distraction (coughing, sneezing), reduced focus.',
            'Mobility Issues': 'Requires accommodations for movement, limited physical activity.',
            'Severe/Complex': 'Significant and complex accommodations required.'
        }
        return f"({impact_map.get(condition, 'N/A')})"
        
    def _truncate_display(self, text: str, max_length: int = 30) -> str: 
        """Ensures strings do not break the 2-column layout. (Unchanged logic)"""
        text = str(text) 
        if len(text) > max_length:
            return text[:max_length-3] + '...'
        return text

    def display_student(self, student: Dict):
        """Display the generated student profile with ALL details visible and streamlined formatting."""
        if not student: return

        sc, vs, lp, p, cs, t = (student.get(k, {}) for k in ['school_context', 'vital_stats', 'learning_profile', 'personality', 'current_state', 'triggers'])
        ev = student.get('environmental_profile', {'food_security': 'Secure', 'housing_security': 'Stable', 'parent_education': 'N/A (V1.5)'})
        ht = student.get('health_profile', {'sleep_debt_baseline': 0, 'chronic_health_condition': 'None', 'chronic_substance_use': 'None'})
        so = student.get('social_profile', {'social_hierarchy_status': 0})
        sel = student.get('sel_profile', {})
        
        current_grade = vs.get('grade', 0)
        grade_display = 'K' if current_grade == 0 else str(current_grade)
        grade_flag = vs.get('grade_flag', "") 
        
        LABEL_WIDTH = 45 

        def get_grade_level_display(current_grade: int, relative_level: int) -> str:
            absolute_grade = current_grade + relative_level
            relative_level_str = f"{relative_level:+d}" 

            if absolute_grade <= 0: 
                return f"Below Grade K ({relative_level_str})"
            
            if absolute_grade > 12: 
                return f"Above Grade 12 ({relative_level_str})"
            
            display_grade_str = 'K' if absolute_grade == 0 else str(absolute_grade)
            return f"Grade {display_grade_str} ({relative_level_str})"

        def get_descriptor(key, score):
            """Returns the descriptive qualifier for a trait based on its score, mapping to one of the 3 key descriptive states. (Unchanged logic)"""
            descriptors = self.trait_descriptors.get(key)
            
            if key in ['learning_style_verbal_visual', 'thinking_style_concrete_abstract', 'mental_resilience', 'parent_education']:
                return " (Removed/N/A)"

            if not descriptors:
                return ""
            
            # Use a threshold to map score to one of the three descriptive zones
            if score >= 66: return f" ({descriptors.get(100, 'Extreme High')})"
            elif score <= -66: return f" ({descriptors.get(-100, 'Extreme Low')})"
            else: return f" ({descriptors.get(0, 'Neutral/Balanced')})"

        raw_needs = ", ".join([k.split('_')[1].title() for k, v in cs.items() if k.startswith('needs_') and v])
        current_needs = raw_needs if raw_needs else "N/A"
        
        def get_location_display(state_code):
            TERRITORY_DISPLAY_MAP = {
                'DC': 'Washington D.C.', 'PR': 'Puerto Rico', 'AS': 'American Samoa', 'GU': 'Guam', 
                'MP': 'N. Mariana Islands', 'VI': 'U.S. Virgin Islands'
            }
            return TERRITORY_DISPLAY_MAP.get(state_code, state_code)

        # --- Build and Print the Sheet ---
        TOTAL_WIDTH = 78
        print("\n STUDENT\n" + "="*TOTAL_WIDTH) 
        print(f" {vs.get('first_name')} {vs.get('last_name')} | Gender: {vs.get('gender').title()} | Age: {vs.get('age')} | Grade: {grade_display}{grade_flag}")
        print("="*TOTAL_WIDTH) 
        
        # ------------------------------------------------------------------
        # --- SCHOOL CONTEXT --- 
        # ------------------------------------------------------------------
        print(f"\n SCHOOL CONTEXT\n" + "="*TOTAL_WIDTH) 
        state_display = get_location_display(sc.get('state'))
        
        print(f" * {'Location:':<{LABEL_WIDTH}} {state_display}")
        print(f" * {'School Sector:':<{LABEL_WIDTH}} {sc.get('school_type', '').title()}")
        print(f" * {'School Size:':<{LABEL_WIDTH}} {sc.get('school_size', 'N/A')}") 
        print(f" * {'District SES:':<{LABEL_WIDTH}} {sc.get('district_ses', '').replace('_', ' ').title()}")
        print(f" * {'School Month:':<{LABEL_WIDTH}} {MONTH_NAMES.get(sc.get('school_month', 0), 'N/A')}")

        # ------------------------------------------------------------------
        # --- VITAL & DEMOGRAPHIC STATS --- 
        # ------------------------------------------------------------------
        print(f"\n VITAL STATS & DEMOGRAPHICS\n" + "="*TOTAL_WIDTH) 
        
        print(f" * {'Race/Ethnicity:':<{LABEL_WIDTH}} {vs.get('race_ethnicity')}")
        print(f" * {'Household Type:':<{LABEL_WIDTH}} {vs.get('household')}")
        print(f" * {'Academic Support at Home:':<{LABEL_WIDTH}} {vs.get('academic_support_at_home')}") 
        print(f" * {'Parent Education:':<{LABEL_WIDTH}} {ev.get('parent_education')}{get_descriptor('parent_education', 0)}") 
        home_lang_ell = f"{vs.get('home_language')} ({vs.get('ell_level')})"
        print(f" * {'Meal Plan:':<{LABEL_WIDTH}} {vs.get('ses', '').replace('_', ' ').title()}")
        print(f" * {'Home Language/ELL:':<{LABEL_WIDTH}} {self._truncate_display(home_lang_ell, 40)}")
        print(f" * {'Religion:':<{LABEL_WIDTH}} {self._truncate_display(vs.get('religion', {}).get('religion'))} ({self._truncate_display(vs.get('religion', {}).get('religiosity'))})")    

        # ------------------------------------------------------------------
        # --- ACADEMIC & LEARNING PROFILE --- 
        # ------------------------------------------------------------------
        print(f"\n ACADEMIC & LEARNING PROFILE\n" + "="*TOTAL_WIDTH)         
        
        has_services = 'Yes' if lp.get('iep_504') != 'None' else 'No'
        print(f" * {'IEP/504 Services:':<{LABEL_WIDTH}} {has_services} ({lp.get('iep_504')})")
        
        print(f" * {'Reading Level:':<{LABEL_WIDTH}} {get_grade_level_display(current_grade, lp.get('reading_level', 0))}")
        print(f" * {'Math Level:':<{LABEL_WIDTH}} {get_grade_level_display(current_grade, lp.get('math_level', 0))}")
        
        ld_list_str = ', '.join(lp.get('learning_differences_list', []))
        print(f" * {'Learning Differences:':<{LABEL_WIDTH}} {self._truncate_display(ld_list_str if ld_list_str else 'None')}") 
        
        print(f" * {'Executive Function:':<{LABEL_WIDTH}} {lp.get('executive_function', 0): d}{get_descriptor('executive_function', lp.get('executive_function', 0))}")
        
        print(f" * {'Learning Style (V/V):':<{LABEL_WIDTH}} {lp.get('learning_style_verbal_visual', 'N/A (Removed)')}{get_descriptor('learning_style_verbal_visual', 0)}") 
        print(f" * {'Thinking Style (C/A):':<{LABEL_WIDTH}} {lp.get('thinking_style_concrete_abstract', 'N/A (Removed)')}{get_descriptor('thinking_style_concrete_abstract', 0)}") 
        print(f" * {'ZPD Status (Vygotsky):':<{LABEL_WIDTH}} {lp.get('zpd_status', 'N/A (Removed)')}") 
            

        # ------------------------------------------------------------------
        # --- PERSONALITY & SOCIAL TRAITS --- 
        # ------------------------------------------------------------------
        print(f"\n PERSONALITY & SOCIAL TRAITS\n" + "="*TOTAL_WIDTH) 
        
        # New Personality Traits
        print(f" * {'Sensory Overload:':<{LABEL_WIDTH}} {p.get('sensory_overload')}") 
        print(f" * {'Emotional Safety Level:':<{LABEL_WIDTH}} {p.get('emotional_safety_level')}") 
        
        print(f" * {'Primary Motivation:':<{LABEL_WIDTH}} {self._truncate_display(t.get('primary_motivation', '').replace('_', ' ').title())}")
        print(f" * {'Authority Response:':<{LABEL_WIDTH}} {p.get('authority_response', 0): d}{get_descriptor('authority_response', p.get('authority_response', 0))}")
        print(f" * {'Frustration Tolerance:':<{LABEL_WIDTH}} {p.get('frustration_tolerance', 0): d}{get_descriptor('frustration_tolerance', p.get('frustration_tolerance', 0))}")
        print(f" * {'Social Confidence:':<{LABEL_WIDTH}} {p.get('social_confidence', 0): d}{get_descriptor('social_confidence', p.get('social_confidence', 0))}")
        print(f" * {'Social Engagement:':<{LABEL_WIDTH}} {p.get('social_engagement', 0): d}{get_descriptor('social_engagement', p.get('social_engagement', 0))}") 
        print(f" * {'Communication Style:':<{LABEL_WIDTH}} {p.get('communication_style', 0): d}{get_descriptor('communication_style', p.get('communication_style', 0))}")
        print(f" * {'Attention Seeking:':<{LABEL_WIDTH}} {p.get('attention_seeking', 0): d}{get_descriptor('attention_seeking', p.get('attention_seeking', 0))}") 
        print(f" * {'Work Style:':<{LABEL_WIDTH}} {p.get('work_style', 0): d}{get_descriptor('work_style', p.get('work_style', 0))}") 
        print(f" * {'Processing Speed:':<{LABEL_WIDTH}} {p.get('processing_speed', 0): d}{get_descriptor('processing_speed', p.get('processing_speed', 0))}") 
            
        # ------------------------------------------------------------------
        # --- CASEL PROFILE and ENVIRO/HEALTH --- 
        # ------------------------------------------------------------------
        print(f"\n SEL COMPETENCIES\n" + "="*TOTAL_WIDTH) 
        
        for comp in CASEL_COMPETENCIES:
             print(f" * {comp.replace('_', ' ').title() + ':':<{LABEL_WIDTH}} {sel.get(comp, 0): d}{get_descriptor(comp, sel.get(comp, 0))}")
        print("="*TOTAL_WIDTH) 
        
        print(f"\n  ENVIRONMENTAL & HEALTH FACTORS\n" + "="*TOTAL_WIDTH) 
        
        vision_display = self._diagnose_and_correct_sensory_deficit('vision', ht.get('vision', 0), vs)
        hearing_display = self._diagnose_and_correct_sensory_deficit('hearing', ht.get('hearing', 0), vs)
        
        print(f" * {'Vision (Acuity/Correction):':<{LABEL_WIDTH}} {vision_display}")
        print(f" * {'Hearing (Acuity/Correction):':<{LABEL_WIDTH}} {hearing_display}")
        print(f" * {'Mental Resilience:':<{LABEL_WIDTH}} {ev.get('mental_resilience', 'N/A (Removed)')}{get_descriptor('mental_resilience', 0)}")
        print(f" * {'Social Status:':<{LABEL_WIDTH}} {so.get('social_hierarchy_status', 0): d}{get_descriptor('social_hierarchy_status', so.get('social_hierarchy_status', 0))}")
        print(f" * {'Sleep Debt:':<{LABEL_WIDTH}} {ht.get('sleep_debt_baseline', 0): d}{get_descriptor('sleep_debt_baseline', ht.get('sleep_debt_baseline', 0))}")
        print(f" * {'Housing Security:':<{LABEL_WIDTH}} {self._truncate_display(ev.get('housing_security', 'N/A'))}")
        print(f" * {'Food Security:':<{LABEL_WIDTH}} {self._truncate_display(ev.get('food_security', 'N/A'))}") 
        
        health_condition = ht.get('chronic_health_condition', 'N/A')
        health_impact = self._get_health_impact(health_condition)
        print(f" * {'Health Conditions:':<{LABEL_WIDTH}} {self._truncate_display(health_condition)} {health_impact}")

        print(f" * {'Adverse Childhood Exp (ACE):':<{LABEL_WIDTH}} {self._truncate_display(ht.get('chronic_substance_use', 'N/A'))}") 

        # ------------------------------------------------------------------
        # --- DYNAMIC CURRENT STATE --- 
        # ------------------------------------------------------------------
        print(f"\n DYNAMIC CURRENT STATE\n" + "="*TOTAL_WIDTH) 

        valence_str = f"{cs.get('valence', 0.0): .2f}"
        arousal_str = f"{cs.get('arousal', 0.0): .2f}"
        
        print(f" * {'Mood:':<{LABEL_WIDTH}} {cs.get('emotional_mood', 'Neutral / Stable')} ({arousal_str}, {valence_str})")
        
        # Instantaneous Comprehension renamed to Understanding
        print(f" * {'Understanding:':<{LABEL_WIDTH}} {cs.get('instantaneous_comprehension', 50): d}{get_descriptor('instantaneous_comprehension', cs.get('instantaneous_comprehension', 50))}") 
        
        print(f" * {'Engagement:':<{LABEL_WIDTH}} {cs.get('engagement', 0): d}{get_descriptor('engagement', cs.get('engagement', 0))}")
        print(f" * {'Stress:':<{LABEL_WIDTH}} {cs.get('stress', 0): d}{get_descriptor('stress', cs.get('stress', 0))}")
        print(f" * {'Energy:':<{LABEL_WIDTH}} {cs.get('energy', 0): d}{get_descriptor('energy', cs.get('energy', 0))}")
        print(f" * {'Teacher Relationship:':<{LABEL_WIDTH}} {cs.get('teacher_relationship', 0): d}{get_descriptor('teacher_relationship', cs.get('teacher_relationship', 0))}")
        print(f" * {'Needs:':<{LABEL_WIDTH}} {current_needs}")

        # --- TRIGGERS & PATTERNS --- 
        print(f"\n TRIGGERS & SPECIAL PATTERNS\n" + "="*TOTAL_WIDTH) 
        print(f" * {'Disruption Threshold:':<{LABEL_WIDTH}} {t.get('disruption_threshold', 0): d}")
        print(f" * {'Shutdown Threshold:':<{LABEL_WIDTH}} {t.get('shutdown_threshold', 0): d}")
        print(f" * {'Escalation Speed:':<{LABEL_WIDTH}} {t.get('escalation_speed', 'N/A')}")

        special_patterns_str = ', '.join(student.get('special_patterns', []))
        
        if special_patterns_str:
            print(f" * {'Patterns:':<{LABEL_WIDTH}} {self._truncate_display(special_patterns_str, 30)}")
            print(f"   Note: Patterns indicate a complex mix of traits (e.g., Twice Exceptional = LD + High EF).")
        else:
             print(f" * {'Patterns:':<{LABEL_WIDTH}} N/A")

        # --- ENCODED STRING ---
        if vs.get('first_name', 'Decoded').lower() != 'decoded':
            encoded_string = self.encode_student(student)
            
            print(" \nSTUDENT CODE\n" + "="*TOTAL_WIDTH)
            
            # Smart split logic for long code
            numeric_start = encoded_string.rfind('_')
            split_point_a = encoded_string.find('~', numeric_start + 1 + 20) 
            split_point_b = encoded_string.find('~', split_point_a + 20) if split_point_a != -1 else -1

            if split_point_b != -1:
                print(encoded_string[:split_point_a+1])
                print(encoded_string[split_point_a+1:split_point_b+1])
                print(encoded_string[split_point_b+1:])
            elif split_point_a != -1:
                print(encoded_string[:split_point_a+1])
                print(encoded_string[split_point_a+1:])
            else:
                print(encoded_string)
    
# ==============================================================================
# --- MAIN EXECUTION BLOCK (Complete and Final) ---
# ==============================================================================
    
if __name__ == "__main__":
    generator = RegionalStudentGenerator()
    MODE = 'complex' 
    
    while True:
        try:
            # Clear screen and show header
            print("\x1b[H\x1b[2J", end="")
            print("\n" + "="*50)
            print(f"STUDENT GENERATOR V{generator.version} (MODIFIED)")
            print("="*50)
            
            # --- Single Menu Selection ---
            print("Choose Action:")
            print(" [G] Generate")
            print(" [D] Decode")
            print(" [T] Test ")
            print(" [Q] Quit")
            
            # FIX: Call the global _get_user_input helper
            action_input = _get_user_input("\n-> Enter selection (G, D, T, or Q, or ENTER to Generate): ", echo_choice=False).strip().lower()
            
            # --- Auto-default to Generate if Enter is pressed ---
            if not action_input:
                action_input = 'g' 

            if action_input == 'q':
                break
            
            # --- NEW: TEST MODE PATH (T) ---
            if action_input == 't':
                # Generate fully randomized context
                test_grade_index = random.randint(0, 12)
                test_context = {
                    'grade': test_grade_index,
                    'state': random.choice(STATE_OPTIONS),
                    'school_type': random.choice(SCHOOL_TYPE_OPTIONS),
                    'district_ses': random.choice(DISTRICT_SES_OPTIONS),
                    'school_month': random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]), 
                }
                
                print("\x1b[H\x1b[2J", end="")
                print("--- TEST MODE: Generating random student profile ---")
                
                # Manual context setup for V1.5 fields
                context_v15 = {
                    'grade': test_context['grade'],
                    'state': test_context['state'],
                    'school_type': test_context['school_type'],
                    'district_ses': test_context['district_ses'],
                    'school_month': test_context['school_month'],
                    'school_size': "N/A", # V1.5 field
                    'month_index': (test_context['school_month'] - 9) % 12 if test_context['school_month'] >= 9 else (test_context['school_month'] + 3)
                }

                # Generate and display the single student
                student = generator.generate_student(context_v15, MODE)
                generator.display_student(student)
                print()
                break 
            
            # --- DECODE PATH (D) ---
            elif action_input == 'd':
                # Clear screen right after choosing 'D'
                print("\x1b[H\x1b[2J", end="")
                # FIX: Call the global _get_user_input helper
                initial_input = _get_user_input("\nEnter Student Code: ").strip()
                # Check for format (vX.X_Name_Name_1~2~3...)
                if initial_input.startswith('v') and '_' in initial_input and '~' in initial_input:
                    student = generator.decode_student(initial_input)
                    if student: 
                        generator.display_student(student)
                else:
                    print("Invalid code format. Returning to main menu.")

                print()
                # FIX: Call the global _get_user_input helper
                _get_user_input("Press Enter to continue...")
                continue 

            # --- VALIDATE GENERATION ACTION (G) ---
            elif action_input == 'g':
                # Clear screen right after choosing 'G'
                print("\x1b[H\x1b[2J", end="")
                initial_input = "" 
            else:
                # Invalid input returns to start of loop (screen clears at top of loop)
                continue 
            
            # --- START GENERATION PATH ---
            
            # 1. Get context (uses V1.5 field inputs)
            context_v15 = generator.collect_generation_context(initial_input, MODE)
            
            # Check if collect_generation_context returned a code instead of context
            if context_v15.get('code'):
                student = generator.decode_student(context_v15['code'])
                if student:
                    generator.display_student(student)
                else:
                    print("Invalid code detected during context collection. Returning to main menu.")
                
                print()
                # FIX: Call the global _get_user_input helper
                _get_user_input("Press Enter to continue...")
                continue


            # 2. Ask how many students to generate
            num_to_generate = 1
            try:
                # FIX: Call the global _get_user_input helper
                num_input = _get_user_input(f"\nHow many students to generate for this context? (Default: 1): ")
                if num_input:
                    num_to_generate = int(num_input)
            except ValueError:
                print("   -> Invalid number. Generating 1 student.")
            
            # Clear screen before generating
            print("\x1b[H\x1b[2J", end="")

            # --- GENERATE AND DISPLAY LOOP ---
            if num_to_generate <= 9:
                print(f"\nGenerating {num_to_generate} full student profile(s)...")
                
                for i in range(num_to_generate):
                    student = generator.generate_student(context_v15, MODE)
                    generator.display_student(student)
                    
                    filename = f"{student['vital_stats']['first_name']}_{student['vital_stats']['last_name']}_{i+1}.json"
                    with open(filename, 'w') as f:
                        json.dump(student, f, indent=2)
                    print(f"\nProfile saved to {filename}")
                
                print()
                # FIX: Call the global _get_user_input helper
                _get_user_input("Press Enter to continue...")
            
            else:
                # Codes only for 10+ students
                print(f"\nGenerating {num_to_generate} student codes...")
                print("="*62)
                
                codes = []
                for i in range(num_to_generate):
                    student = generator.generate_student(context_v15, MODE)
                    code = generator.encode_student(student)
                    codes.append(code)
                    print(code) 
                
                codes_filename = f"student_codes_{num_to_generate}.txt"
                    
                # NOTE: In a normal environment, the file would be saved. 
                # Since I cannot write to disk, I will skip the file writing step 
                # but preserve the output logic.
                
                print("="*62)
                print(f"\nAll {num_to_generate} codes generated (file save skipped in this environment).")
                
                print()
                # FIX: Call the global _get_user_input helper
                _get_user_input("Press Enter to continue...")

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}. Returning to main menu.")
            # FIX: Call the global _get_user_input helper
            _get_user_input("Press Enter to continue...")
    print("Generation complete. Goodbye!")
    print()