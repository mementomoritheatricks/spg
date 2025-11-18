GDD: Student Profile Variables 
(SPG v1.5.06 — WIP)

The student profile is composed of 62 elements defining a student's history and current physical/emotional state. Variables are classified as Chronic (set once) or Dynamic (altered by simulation events).

Chronic Variables
These variables are permanent characteristics of the student and their environment.

Contextual & Demographic Traits
These cover the student's personal and institutional background. They establish who the student is and where they come from.

Grade (grade) The student's current academic level.
Values: K, 1 through 12.

State (state) U.S. State or Territory.
Values: New York, California, Maine, Florida, U.S. Virgin Islands, Puerto Rico, etc.

District SES (district_ses) Socioeconomic level of the local community/district.
Values: Working Class, Lower-Middle Class, Middle-Class, Upper-Middle Class, Upper Class.

School Type (school_type) The school's operational sector.
Values: Public, Private, Charter, Magnet.

Race/Ethnicity (race_ethnicity) The student's primary race or ethnicity.
Values: White, Black, Hispanic/Latino, Asian, etc.

Gender (gender) The student's gender identity.
Values: Male, Female, Non-Binary.

Age (age) The student's actual age.
Values: 5-19 years

Household SES (ses) Household socioeconomic status defined by meal plan enrollment.
Values: Free, Reduced Cost, None.

Household (household) The primary household structure.
Values: Two-parent, Single Mom, Grandparent, Foster/Other.

Home Language (home_language) Primary language spoken at home.
Values: English, Spanish, Mandarin, etc.

ELL Level (ell_level) English Language Learner proficiency level.
Values: None, Newcomer, Developing, Expanding, Bridging.

Religion (religion) General religious affiliation.
Values: Protestant, Catholic, None/Secular, Muslim, etc.

Denomination (denomination) Specific religious subgroup.
Values: None, Baptist, Methodist, Presbyterian, etc.

Religiosity (religiosity) Family's level of religious devotion.
Values: N/A, Very active, Active, Occasional, Cultural, Nominal.

Learning & Cognitive Baseline
These define the student's intrinsic abilities and cognitive challenges related to academic work.

Academic Support at Home (academic_support_at_home) Level of non-school academic assistance received from family.
Values: High, Medium, Low, None.

Reading Level (reading_level) Student's reading skills relative to grade level.
Scale: -2 (2 grades behind) to +3 (3 grades ahead).

Math Level (math_level) Student's math proficiency relative to grade level.
Scale: -2 (2 grades behind) to +3 (3 grades ahead).

IEP/504 Status (iep_504) Formal special services status.
Values: None, IEP, 504 Plan.

Executive Function (executive_function) Capacity for planning, self-control, and organization.
Scale: -100 (Max Support) / 0 (Grade Capable) / 100 (Independent).

Learning Differences Mask (ld_mask) Mask of all chronic learning differences present.
Examples: ADHD, Dyslexia, Autism Spectrum (encoded as a binary mask).

Personality & Social Style
These describe the student's fundamental temperament and default modes of interacting with others, their work, and authority figures. It creates the student's "default setting" in social situations.

Authority Response (authority_response) Tendency to comply with/challenge authority.
Scale: -100 (Rebellious) / 0 (Compliant) / 100 (Eager/Seeking).

Frustration Tolerance (frustration_tolerance) Capacity to handle setbacks before acting out/shutting down.
Scale: -100 (Hair Trigger) / 0 (Resilient) / 100 (Unflappable).

Social Confidence (social_confidence) Internal feeling of competence in social situations.
Scale: -100 (Isolated/Shy) / 0 (Capable) / 100 (Architect).

Communication Style (communication_style) How verbose/reserved the student is.
Scale: -100 (Non-verbal) / 0 (Conversational) / 100 (Verbose).

Attention Seeking (attention_seeking) Tendency toward seeking teacher/peer focus.
Scale: -100 (Avoids) / 0 (Appropriate) / 100 (Disruptive).

Social Engagement (social_engagement) Desire and frequency of interaction with peers.
Scale: -100 (Avoids Interaction) / 0 (Participates) / 100 (Hyper-Social).

Work Style (work_style) Approach to academic tasks (independence, drive, pace).
Scale: -100 (Needs Supervision) / 0 (Self-Starter) / 100 (Perfectionist).

Processing Speed (processing_speed) How quickly the student takes in/responds to information.
Scale: -100 (Very Slow) / 0 (Average) / 100 (Impulsive/Fast).

Sensory Overload (sensory_overload) Baseline sensitivity to environmental stimuli (noise, light, crowds).
Values: High, Normal, Low.

Emotional Safety Level (emotional_safety_level) Chronic feeling of security/vulnerability in the classroom.
Values: Guarded/Fearful, Cautious/Nervous, Open/Secure.

Social Hierarchy Status (social_hierarchy_status) The student's perceived status among peers.
Scale: -100 (Target/Outcast) / 0 (Average Peer) / 100 (Leader).

Primary Motivation (primary_motivation) What drives the student's effort.
Values: Teacher Praise, Peer Approval, Grades, Intrinsic.

Environmental & Health Security
These cover external and internal factors that influence the student's stress levels and basic needs, often linking social status to physical well-being.

Housing Security (housing_security) Chronic stability of the living situation.
Values: Stable, Temporary/Shared, Insecure/Homeless.

Food Security (food_security) Regular access to sufficient nutritious food.
Values: Secure, Low Security, Insecure.

Sleep Debt Baseline (sleep_debt_baseline) Chronic sleep deficit impacting daily function.
Scale: -100 (Severe Debt) / 0 (Rested) / 100 (Sluggish).

Chronic Health Condition (chronic_health_condition) Long-term health issues and potential classroom impact.
Values: None, Chronic Pain/Fatigue, Allergies/Respiratory, Mobility, Severe/Complex.

Adverse Childhood Experience (ACE) (chronic_substance_use) Adverse Childhood Experience (ACE) in the student's background.
Examples: Parent/Sibling Death, Substance Abuse in Home, High-Frequency Moving.

Disruption Threshold (disruption_threshold) Stress point where internal pressure causes external disruption.
Scale: -100 to 100.

Shutdown Threshold (shutdown_threshold) Stress point where internal pressure causes withdrawal/shutdown.
Scale: -100 to 100.

Special Pattern Mask (pattern_mask) Complex trait patterns:
Powder Kegs have high potential for disruption (disruption_threshold) combined with extremely low frustration tolerance, likely leading to explosive outbursts.
Ghost Students actively avoid all social and academic engagement (social_confidence is very low), becoming virtually invisible in the classroom.
Social Architects possess extremely high social confidence and engagement, often holding a leadership role (social_hierarchy_status is high) in the peer group).
ADHD Cycle Breakers have severe executive function challenges (ADHD) but maintain strong self-management skills, breaking the typical cycle of disorganization.

Social Emotional Learning (SEL)
Based on the CASEL framework, these define the student's long-term competence in navigating emotions, relationships, and decision-making. These are the student's skills in managing themselves and interacting socially.

Self-Awareness (self_awareness) CASEL: Ability to recognize one's own emotions.
Scale: -100 (Unaware) / 0 (Monitoring) / 100 (Insightful).

Self-Management (self_management) CASEL: Ability to regulate emotions and behaviors.
Scale: -100 (Disorganized) / 0 (Goal-Oriented) / 100 (Disciplined).

Social Awareness (social_awareness) CASEL: Ability to understand social/ethical norms and others' emotions.
Scale: -100 (Insensitive) / 0 (Empathetic) / 100 (Tuned-In).

Relationship Skills (relationship_skills) CASEL: Ability to establish and maintain relationships.
Scale: -100 (Conflict-Prone) / 0 (Collaborative) / 100 (Mediator).

Responsible Decision Making (responsible_decision_making) CASEL: Ability to make constructive choices.
Scale: -100 (Reckless) / 0 (Thoughtful) / 100 (Ethical).

Dynamic Variables
This section groups the characteristics that are volatile and represent the student's current, moment-to-moment experience in the classroom. These variables are the core drivers of behavior and are changed directly by simulation events (e.g., a stressful task, a teacher intervention).

Core State Variables 
These include primary fluctuating states like Engagement, Stress, and Energy. These values are the direct targets for most simulation events.

Engagement (engagement) Level of investment and focus in the current activity.
Scale: -100 (Checked Out) / 0 (Participating) / 100 (Deeply Engaged).
Mutability: High

Stress (stress) Current level of internal pressure or tension.
Scale: -80 (Relaxed/Bored) / 0 (Baseline) / 100 (Panicked).
Mutability: High

Teacher Relationship (teacher_relationship) Current perceived quality of the bond with the teacher.
Scale: -100 (Hostile) / 0 (Neutral) / 100 (Dependent).
Mutability: Medium

Energy (energy) Physical and mental energy level.
Scale: -100 (Lethargic) / 0 (Functional) / 100 (Hyper-Active).
Mutability: High

Instantaneous Comprehension (Understanding) 
This variable reflects how well the student is currently processing new information, making it a critical measure of the effectiveness of the current learning environment.

Instantaneous Comprehension (Understanding) (instantaneous_comprehension) Current ability to process and act on new academic information.
Scale: -100 (Failing) / 0 (Reteach Needed) / 100 (Mastery).
Mutability: Medium

Needs 
This value signals immediate physical needs (Hungry, Bathroom, Sensory), which exert a high, immediate pressure on the student's Stress and Engagement levels. Can hold multiple needs within one value (i.e., 5 = Hungry plus Sensory)

Needs (needs_mask) Immediate physiological/sensory needs.
Flags: 1= Hungry, 2= Bathroom, 4= Sensory.
Mutability: High

Plutchik Emotions 
These are the eight primary emotional intensities (Joy, Anger, Fear, Sadness, etc.). They are designated as Derived variables, meaning they are not changed directly by events but are calculated based on the student's current values for Stress, Engagement, and Energy.

Plutchik Emotions (joy, sadness, trust, disgust, fear, anger, surprise, anticipation) The eight primary derived emotional intensities.
Scale: 0.0 to 100.0 (Intensity).
Mutability: Derived (Calculated from Stress, Engagement, and Energy).

Interactions
The following logic defines how a student's permanent traits and current conditions interact, forming the core mechanics of the simulation.

Chronic to Dynamic State (Baseline Influence)
This relationship defines the student's chronic tendencies, influencing the starting point and limits for their mutable (dynamic) emotional and physical states.
Executive Function (executive_function) affects Instantaneous Comprehension (instantaneous_comprehension): High Executive Function generally leads to a higher baseline level of Comprehension, making it easier for the student to learn.

Food/Housing Security (food_security, housing_security) affects Stress (stress) and Energy (energy): Insecure conditions (like lacking stable housing or food) increase the student's baseline Stress and lower their baseline Energy.

Sleep Debt Baseline (sleep_debt_baseline) affects Energy (energy): High chronic Sleep Debt directly lowers the student's baseline Energy level.

Social Hierarchy Status (social_hierarchy_status) affects Engagement (engagement): A high status among peers often leads to a higher baseline Engagement, as the student feels more comfortable and seen.

Chronic Trait to Behavior Thresholds (Tipping Points)
This link determines the student's tipping points and behavioral speed when under duress.

Frustration Tolerance (frustration_tolerance) affects Escalation Speed: Low Tolerance means the student will have a Fast Escalation Speed, leading to quick reactions to triggers.

Social Confidence (social_confidence) affects Shutdown Threshold (shutdown_threshold): Low Social Confidence often results in a lower Shutdown Threshold, meaning the student withdraws faster under social pressure.

Dynamic State to Dynamic State (Derivation)
This link describes how the primary mutable states mathematically generate immediate emotional outcomes (Plutchik Emotions) and current cognitive ability.
Stress (stress) derives Fear, Anger, and Disgust (Plutchik Emotions): High Stress levels result in high intensities of Fear and Anger.

Engagement (engagement) derives Joy, Sadness, and Anticipation (Plutchik Emotions): High Engagement results in high Joy and Anticipation; conversely, low Engagement drives Sadness.

Stress/Engagement (stress, engagement) derive Instantaneous Comprehension (instantaneous_comprehension): High Stress combined with Low Engagement results in decreased Comprehension, as current mental state interferes with learning.

Arousal and Valence (A/V)
The simulation maps the student's emotional state onto the Russell Circumplex Model using two coordinates: Valence and Arousal. These coordinates define the student's overall emotional mood.

Valence
Valence measures Pleasantness/Unpleasantness, indicating how good or bad the student feels overall. It is derived mathematically from the average intensity of positive versus negative Plutchik emotions.
Scale: It ranges from -1.0 (Very Unpleasant, e.g., sadness/anger) to +1.0 (Very Pleasant, e.g., joy/trust).

Arousal
Arousal measures Intensity/Energy Level. It indicates how activated, alert, or intense the student's feeling is, regardless of whether that feeling is positive or negative. It is derived mathematically from the overall intensity of all Plutchik emotions.
Scale: It ranges from -1.0 (Sleepy/Calm) to +1.0 (Excited/Furious).
Example: A high Arousal score could mean the student is highly excited (positive Valence) or highly anxious (negative Valence). The two coordinates together provide the final "Emotional Mood" label.

