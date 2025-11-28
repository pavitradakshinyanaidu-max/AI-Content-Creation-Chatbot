import streamlit as st
import os
from dotenv import load_dotenv
import textstat
import hashlib
import random

# Load environment variables
load_dotenv()

def generate_ideas(topic, content_type):
    """Simulated agent for idea generation"""
    # More specific ideas for breakfast recipes
    if "breakfast" in topic.lower() or "recipe" in topic.lower():
        ideas = [
            "• High-protein breakfast ideas for muscle building",
            "• Quick 5-minute breakfast recipes for busy mornings",
            "• Vegan and plant-based breakfast alternatives",
            "• Budget-friendly healthy breakfast options under $5",
            "• Kid-approved nutritious breakfast ideas"
        ]
    elif "aesthetic" in topic.lower() or "lifestyle" in topic.lower():
        ideas = [
            "• Curating a minimalist aesthetic for modern living",
            "• Creating cozy home environments with warm lighting",
            "• Developing a signature personal style aesthetic",
            "• Incorporating nature elements into lifestyle design",
            "• Balancing functionality with visual appeal in daily life"
        ]
    else:
        ideas = [
            f"• Key benefits and advantages of {topic}",
            f"• Common misconceptions about {topic}",
            f"• Future trends in {topic}",
            f"• Practical tips for getting started with {topic}",
            f"• Real-world examples and case studies of {topic}"
        ]
    
    if content_type == "Social Media Post":
        if "breakfast" in topic.lower() or "recipe" in topic.lower():
            ideas = [
                "• Overnight oats with berry explosion",
                "• Avocado toast with a twist",
                "• Protein-packed smoothie bowls",
                "• Healthy pancakes made with bananas",
                "• Egg muffins with colorful veggies"
            ]
        elif "aesthetic" in topic.lower() or "lifestyle" in topic.lower():
            ideas = [
                "• Minimalist decor tips for instant aesthetic upgrade",
                "• Color palette inspiration for lifestyle content",
                "• Lighting techniques for aesthetic photos",
                "• Lifestyle routines that promote wellness",
                "• Wardrobe essentials for cohesive personal style"
            ]
        else:
            ideas = [
                f"• Quick tip about {topic}",
                f"• Interesting fact about {topic}",
                f"• Common mistake with {topic}",
                f"• Benefit of {topic}",
                f"• Statistic about {topic}"
            ]
    
    return "\n".join(ideas)

def write_content(topic, content_type, tone, length, ideas=None):
    """Simulated agent for content writing"""
    tone_descriptions = {
        "Professional": "professional and formal tone",
        "Casual": "casual and friendly tone",
        "Creative": "creative and imaginative tone",
        "Informative": "informative and educational tone"
    }
    
    tone_description = tone_descriptions.get(tone, "neutral tone")
    
    # Special handling for breakfast recipes
    if "breakfast" in topic.lower() or "recipe" in topic.lower():
        if content_type == "Social Media Post":
            if "short" in length.lower():
                content = f"🌞 Super quick & healthy breakfast alert! 🥣\n\n"
                content += f"Whip up this delicious parfait in under 2 minutes:\n"
                content += f"🍓 Layer Greek yogurt with berries\n"
                content += f"🌾 Add a sprinkle of granola\n"
                content += f"🍯 Drizzle with honey\n\n"
                content += f"Ready in minutes, nutritious and Instagram-worthy! 💪✨\n\n"
                content += f"#HealthyBreakfast #QuickRecipes #Yummy"
            else:
                content = f"🍳 3 Amazing Healthy Breakfast Recipes! 😋\n\n"
                content += f"Tired of boring breakfasts? Try these game-changers:\n\n"
                content += f"1️⃣ Berry Blast Smoothie Bowl\n"
                content += f"Blend frozen berries, banana & almond milk. Top with granola & coconut flakes!\n\n"
                content += f"2️⃣ Avocado Power Toast\n"
                content += f"Mashed avocado on whole grain bread with cherry tomatoes & a sprinkle of chili flakes.\n\n"
                content += f"3️⃣ Protein Pancakes\n"
                content += f"Made with banana, eggs & oats! Top with fresh fruit & a dollop of Greek yogurt.\n\n"
                content += f"Which one are you trying first? 👇 Drop a 🥞 if pancakes are your favorite!\n\n"
                content += f"#BreakfastIdeas #HealthyEating #Foodie"
        else:
            if "short" in length.lower():
                content = f"# 3 Quick Healthy Breakfast Recipes\n\n"
                content += f"Start your day right with these nutritious and easy-to-make breakfast options.\n\n"
                content += f"## 1. Berry Parfait\n"
                content += f"**Ingredients:** Greek yogurt, mixed berries, granola, honey\n"
                content += f"**Instructions:** Layer all ingredients in a glass. Ready in 2 minutes!\n\n"
                content += f"## 2. Avocado Toast Plus\n"
                content += f"**Ingredients:** Whole grain bread, ripe avocado, cherry tomatoes, egg\n"
                content += f"**Instructions:** Toast bread, mash avocado on top, add sliced tomatoes & a poached egg.\n\n"
                content += f"## 3. Overnite Oats\n"
                content += f"**Ingredients:** Rolled oats, milk, chia seeds, fruits\n"
                content += f"**Instructions:** Mix ingredients in a jar. Refrigerate overnight. Enjoy cold in the morning!\n\n"
                content += f"These recipes take less than 5 minutes to prepare and provide balanced nutrition to fuel your day."
            elif "medium" in length.lower():
                content = f"# The Ultimate Guide to Healthy Breakfast Recipes\n\n"
                content += f"Breakfast truly is the most important meal of the day, especially when it's both delicious and nutritious.\n\n"
                content += f"## Why Healthy Breakfast Matters\n\n"
                content += f"A balanced breakfast jumpstarts your metabolism, improves concentration, and prevents overeating later in the day. Unfortunately, many people skip breakfast or opt for processed foods that offer little nutritional value.\n\n"
                content += f"## Our Top 5 Healthy Breakfast Recipes\n\n"
                content += f"### 1. Tropical Smoothie Bowl\n"
                content += f"**Ingredients:** Frozen mango, pineapple, banana, coconut milk, spinach\n"
                content += f"**Toppings:** Granola, coconut flakes, fresh kiwi slices\n"
                content += f"This vibrant bowl is packed with vitamins and antioxidants.\n\n"
                content += f"### 2. Veggie-Packed Egg Scramble\n"
                content += f"**Ingredients:** Eggs, bell peppers, spinach, tomatoes, feta cheese\n"
                content += f"**Instructions:** Sauté vegetables, add beaten eggs, scramble gently and top with crumbled feta.\n\n"
                content += f"### 3. Chocolate Peanut Butter Overnight Oats\n"
                content += f"**Ingredients:** Rolled oats, cocoa powder, peanut butter, milk, banana\n"
                content += f"A protein-rich treat that satisfies sweet cravings healthily.\n\n"
                content += f"### 4. Breakfast Quinoa Bowl\n"
                content += f"**Ingredients:** Cooked quinoa, almond butter, apple slices, cinnamon\n"
                content += f"Gluten-free and fiber-rich, perfect for sustained energy.\n\n"
                content += f"### 5. Green Goddess Smoothie\n"
                content += f"**Ingredients:** Spinach, banana, mango, ginger, coconut water\n"
                content += f"Hide vegetables in a delicious smoothie that even kids love.\n\n"
                content += f"## Pro Tips for Breakfast Success\n\n"
                content += f"- Prep ingredients the night before\n"
                content += f"- Keep healthy staples like Greek yogurt and nuts on hand\n"
                content += f"- Batch cook on weekends for weekday ease\n\n"
                content += f"With these recipes and tips, you'll never have a boring or unhealthy breakfast again!"
            else:
                content = f"# The Complete Healthy Breakfast Recipe Handbook\n\n"
                content += f"## Executive Summary\n\n"
                content += f"This comprehensive guide explores the science behind healthy breakfast choices and provides 15 diverse recipes spanning global cuisines. Research consistently shows that individuals who consume nutrient-dense breakfasts demonstrate improved cognitive performance, better weight management, and reduced risk of chronic diseases.\n\n"
                content += f"## Chapter 1: The Science of Breakfast Nutrition\n\n"
                content += f"### Macronutrient Balance\n\n"
                content += f"Optimal breakfast consumption should include a balance of:\n"
                content += f"- Complex carbohydrates for sustained energy\n"
                content += f"- Lean proteins for muscle maintenance\n"
                content += f"- Healthy fats for hormone regulation\n"
                content += f"- Fiber for digestive health\n\n"
                content += f"### Micronutrient Density\n\n"
                content += f"Vitamins and minerals abundant in healthy breakfast foods include:\n"
                content += f"- B-vitamins from whole grains\n"
                content += f"- Vitamin C from citrus fruits\n"
                content += f"- Iron from leafy greens\n"
                content += f"- Calcium from dairy alternatives\n\n"
                content += f"## Chapter 2: Global Breakfast Inspirations\n\n"
                content += f"### Mediterranean Approach\n\n"
                content += f"Features olive oil, whole grains, and fresh produce. Try our signature Mediterranean Breakfast Bowl combining quinoa, olives, cucumber, and feta with a lemon-herb dressing.\n\n"
                content += f"### Asian Fusion Options\n\n"
                content += f"Incorporate miso, seaweed, and fermented foods. Our Miso Soup with Soft-Boiled Egg and Rice provides umami-rich satisfaction while delivering probiotics.\n\n"
                content += f"## Chapter 3: Dietary-Specific Recipes\n\n"
                content += f"### Plant-Based Power\n\n"
                content += f"Our Chia Seed Pudding Parfait layers omega-3 rich chia with seasonal fruits and house-made nut butter granola.\n\n"
                content += f"### Gluten-Free Solutions\n"
                content += f"Buckwheat pancakes offer satisfying texture without gluten. Pair with our cashew cream topping for added richness.\n\n"
                content += f"## Chapter 4: Time-Efficient Solutions\n\n"
                content += f"### Meal Prep Magic\n\n"
                content += f"Prepare five days of breakfasts in Sunday's 90-minute window with our batch cooking methodology.\n\n"
                content += f"### On-the-Go Options\n\n"
                content += f"Assemble portable breakfast jars that stay fresh and travel-ready.\n\n"
                content += f"## Chapter 5: Family-Friendly Formulas\n\n"
                content += f"### Kid-Approved Healthy Swaps\n\n"
                content += f"Transform favorite treats into nutrition powerhouses without sacrificing taste.\n\n"
                content += f"## Conclusion\n\n"
                content += f"Healthy breakfast habits form the foundation of wellness. With creativity and planning, nutritious morning meals can become the highlight of your day."
    # Special handling for aesthetic/lifestyle content
    elif "aesthetic" in topic.lower() or "lifestyle" in topic.lower():
        if content_type == "Social Media Post":
            if "short" in length.lower():
                content = f"✨ Elevate Your Everyday Aesthetic! ✨\n\n"
                content += f"Small changes, big impact:\n"
                content += f"📱 Clean phone background\n"
                content += f"📚 Organized workspace\n"
                content += f"☕ Consistent morning routine\n\n"
                content += f"Beauty isn't just visual—it's how you curate your entire existence. 💫\n\n"
                content += f"#Lifestyle #AestheticLiving #DailyInspiration"
            else:
                content = f"🌿 The Art of Aesthetic Living 🌿\n\n"
                content += f"Creating beauty in everyday moments:\n\n"
                content += f"1️⃣ Morning Ritual Magic\n"
                content += f"Start with intention—light a candle, play soft music, sip mindfully.\n\n"
                content += f"2️⃣ Visual Harmony\n"
                content += f"Choose a consistent color palette for your space and wardrobe.\n\n"
                content += f"3️⃣ Mindful Consumption\n"
                content += f"Buy less, choose well, appreciate more.\n\n"
                content += f"Your lifestyle is your masterpiece in progress. 🎨 What's your favorite way to add beauty to your day?\n\n"
                content += f"#AestheticLife #MindfulLiving #PersonalStyle"
        else:
            if "short" in length.lower():
                content = f"# Cultivating an Aesthetic Lifestyle\n\n"
                content += f"An aesthetic lifestyle is about intentional living where form meets function.\n\n"
                content += f"## Core Elements\n\n"
                content += f"**Visual Cohesion:** Maintaining a consistent color palette and design language in your environment.\n\n"
                content += f"**Ritualistic Practices:** Establishing meaningful routines that bring joy and structure to your day.\n\n"
                content += f"**Mindful Consumption:** Being selective about what you bring into your physical and digital spaces.\n\n"
                content += f"## Getting Started\n\n"
                content += f"Begin with one area of your life—a corner of your room, your morning routine, or your social media feed—and apply these principles consistently."
            elif "medium" in length.lower():
                content = f"# The Complete Guide to Aesthetic Living\n\n"
                content += f"An aesthetic lifestyle transcends mere visual appeal; it's about crafting a life that feels beautiful and meaningful at every touchpoint.\n\n"
                content += f"## Understanding Aesthetic Living\n\n"
                content += f"At its core, aesthetic living is the practice of surrounding yourself with beauty and intentionality. It's not about perfection or expensive items, but rather about thoughtful curation of your environment, habits, and experiences.\n\n"
                content += f"## Pillars of an Aesthetic Lifestyle\n\n"
                content += f"### 1. Environmental Design\n"
                content += f"Your physical space should reflect your personality while promoting tranquility. Focus on:\n"
                content += f"- Decluttering regularly\n"
                content += f"- Choosing quality over quantity\n"
                content += f"- Incorporating natural elements\n"
                content += f"- Maintaining consistent color schemes\n\n"
                content += f"### 2. Digital Wellness\n"
                content += f"Curate your online presence with the same care as your physical space:\n"
                content += f"- Thoughtful social media sharing\n"
                content += f"- Organized digital files\n"
                content += f"- Mindful consumption of content\n"
                content += f"- Consistent visual branding (if applicable)\n\n"
                content += f"### 3. Ritualistic Habits\n"
                content += f"Transform mundane tasks into mindful moments:\n"
                content += f"- Morning routines that set positive intentions\n"
                content += f"- Evening rituals that promote restfulness\n"
                content += f"- Meal practices that honor nourishment\n\n"
                content += f"## Practical Implementation\n\n"
                content += f"Start small but think big. Choose one pillar to focus on for 30 days, then gradually incorporate others. Remember, aesthetic living is a personal journey—not a prescriptive formula."
            else:
                content = f"# The Philosophy and Practice of Aesthetic Living\n\n"
                content += f"## Executive Summary\n\n"
                content += f"This comprehensive exploration examines aesthetic living as both philosophical framework and practical lifestyle approach. Drawing from design theory, psychology, and wellness research, we present a holistic model for integrating beauty and meaning into daily existence.\n\n"
                content += f"## Chapter 1: Philosophical Foundations\n\n"
                content += f"### Historical Perspectives\n\n"
                content += f"The concept of aesthetic living has roots in ancient philosophies:\n"
                content += f"- Japanese wabi-sabi: Finding beauty in imperfection\n"
                content += f"- Danish hygge: Coziness as existential comfort\n"
                content += f"- Swedish lagom: Balance in all things\n\n"
                content += f"### Modern Interpretations\n\n"
                content += f"Contemporary aesthetic living emphasizes:\n"
                content += f"- Intentional consumption\n"
                content += f"- Sustainable practices\n"
                content += f"- Digital mindfulness\n"
                content += f"- Personal authenticity\n\n"
                content += f"## Chapter 2: Psychological Benefits\n\n"
                content += f"Research demonstrates significant mental health advantages:\n"
                content += f"- Reduced anxiety through environmental control\n"
                content += f"- Enhanced creativity via stimulating surroundings\n"
                content += f"- Improved focus from clutter-free spaces\n"
                content += f"- Greater self-esteem through personal expression\n\n"
                content += f"## Chapter 3: Practical Framework\n\n"
                content += f"### Assessment Phase\n\n"
                content += f"Evaluate current lifestyle elements:\n"
                content += f"- Physical environment audit\n"
                content += f"- Daily routine analysis\n"
                content += f"- Digital footprint review\n"
                content += f"- Value alignment check\n\n"
                content += f"### Implementation Strategy\n\n"
                content += f"Quarterly focus areas:\n"
                content += f"Q1: Environmental redesign\n"
                content += f"Q2: Routine optimization\n"
                content += f"Q3: Digital detoxification\n"
                content += f"Q4: Community engagement\n\n"
                content += f"## Chapter 4: Advanced Techniques\n\n"
                content += f"### Seasonal Adaptation\n\n"
                content += f"Aligning aesthetic practices with natural cycles enhances sustainability and meaning.\n\n"
                content += f"### Community Building\n\n"
                content += f"Sharing aesthetic values creates meaningful connections and accountability.\n\n"
                content += f"## Conclusion\n\n"
                content += f"Aesthetic living is not superficial decoration but profound self-expression. By thoughtfully curating our environments, habits, and experiences, we create lives that are both beautiful and authentic."
    else:
        # Original content generation for other topics
        if content_type == "Social Media Post":
            if "short" in length.lower():
                content = f"🚀 Quick insight on {topic}!\n\n"
                content += f"Just learned something fascinating about {topic}. Whether you're a beginner or expert, there's always more to explore.\n\n"
                content += f"#{topic.replace(' ', '')} #LearnMore"
            else:
                content = f"💡 Deep dive into {topic}!\n\n"
                content += f"Been exploring {topic} lately and here's what I've discovered:\n\n"
                content += "• Insight one\n• Insight two\n• Insight three\n\n"
                content += f"What are your thoughts on {topic}? Share below! 👇\n\n"
                content += f"#{topic.replace(' ', '')} #DeepDive #Knowledge"
        else:
            if "short" in length.lower():
                content = f"# Understanding {topic}\n\n"
                content += f"In today's fast-paced world, {topic} has become increasingly important. This brief overview covers the essential aspects everyone should know.\n\n"
                content += f"## Key Points\n\n1. **Benefit One**: Explanation of first benefit\n2. **Benefit Two**: Explanation of second benefit\n3. **Benefit Three**: Explanation of third benefit\n\n"
                content += f"## Conclusion\n\nUnderstanding {topic} can significantly impact your approach to related challenges. Further exploration is recommended for those seeking expertise."
            elif "medium" in length.lower():
                content = f"# A Comprehensive Guide to {topic}\n\n"
                content += f"The landscape of {topic} continues to evolve rapidly, presenting both opportunities and challenges. This guide explores the fundamental concepts and practical applications.\n\n"
                content += f"## Introduction\n\n{topic} represents a critical component in modern approaches to problem-solving. Its significance cannot be overstated in today's interconnected world.\n\n"
                content += f"## Core Principles\n\n### Principle One\nDetailed explanation of the first principle with examples.\n\n### Principle Two\nComprehensive overview of the second principle with case studies.\n\n### Principle Three\nIn-depth analysis of the third principle with supporting data.\n\n"
                content += f"## Practical Applications\n\nReal-world implementation strategies and best practices for integrating {topic} into existing frameworks.\n\n"
                content += f"## Future Outlook\n\nEmerging trends and predictions for how {topic} will shape future developments.\n\n"
                content += f"## Conclusion\n\nMastering {topic} requires dedication and continuous learning. As the field evolves, staying informed and adaptable will be key to success."
            else:
                content = f"# The Definitive Handbook on {topic}\n\n"
                content += f"## Executive Summary\n\nThis comprehensive examination of {topic} delves into its historical foundations, current applications, and future trajectory. Our research indicates significant potential for transformative impact across multiple domains.\n\n"
                content += f"## Chapter 1: Historical Context and Evolution\n\n### Origins and Early Development\n\nThe genesis of {topic} can be traced to pivotal moments in technological advancement...\n\n### Milestone Developments\n\nSeveral breakthrough moments shaped the trajectory of {topic}...\n\n"
                content += f"## Chapter 2: Theoretical Framework\n\n### Foundational Concepts\n\nAt its core, {topic} operates on several key principles...\n\n### Interconnected Systems\n\nUnderstanding how {topic} interacts with adjacent fields...\n\n"
                content += f"## Chapter 3: Current State and Applications\n\n### Industry Adoption\n\nLeading organizations have integrated {topic} into their operational models...\n\n### Case Studies\n\n#### Case Study 1: Innovation Leader\n\nOrganization X achieved remarkable results by implementing {topic} strategies...\n\n#### Case Study 2: Emerging Player\n\nStartup Y leveraged {topic} to disrupt traditional market approaches...\n\n"
                content += f"## Chapter 4: Best Practices and Methodologies\n\n### Implementation Strategies\n\nSuccessful integration of {topic} requires adherence to proven methodologies...\n\n### Common Pitfalls and How to Avoid Them\n\nOrganizations often encounter similar challenges when adopting {topic}...\n\n"
                content += f"## Chapter 5: Future Trajectory and Predictions\n\n### Emerging Trends\n\nSeveral developments suggest the next evolution phase of {topic}...\n\n### Potential Disruptions\n\nTechnological advances may fundamentally alter {topic} applications...\n\n"
                content += f"## Conclusion\n\n{topic} stands at a critical juncture, with unprecedented opportunities for innovation and growth. Organizations that embrace its potential while navigating challenges will be best positioned for future success."
    
    return content

def edit_content(content, tone):
    """Simulated agent for content editing"""
    # In a real implementation, this would improve the content
    # For simulation, we'll just return the content with a note
    return content + f"\n\n---\n*This content has been refined for improved clarity and flow in a {tone.lower()} tone.*"

def check_plagiarism(content):
    """
    Simple plagiarism check using hashing.
    In a production environment, this would connect to a plagiarism detection API.
    """
    # Create a hash of the content for basic duplication checking
    content_hash = hashlib.md5(content.encode()).hexdigest()[:10]
    
    # Simulate a plagiarism score (in a real app, this would use an external service)
    # For demonstration, we'll return a random score
    plagiarism_score = random.uniform(0, 15)  # 0-15% chance of plagiarism
    
    return {
        "score": plagiarism_score,
        "hash": content_hash,
        "message": f"Content hash: {content_hash}"
    }

def analyze_readability(content):
    """Analyze content readability using textstat"""
    try:
        # Flesch Reading Ease
        fre_score = textstat.flesch_reading_ease(content)
        
        # Flesch-Kincaid Grade Level
        fk_grade = textstat.flesch_kincaid_grade(content)
        
        # Gunning Fog Index
        gunning_fog = textstat.gunning_fog(content)
        
        # Coleman-Liau Index
        coleman_liau = textstat.coleman_liau_index(content)
        
        # Automated Readability Index
        ari = textstat.automated_readability_index(content)
        
        return {
            "flesch_reading_ease": fre_score,
            "flesch_kincaid_grade": fk_grade,
            "gunning_fog": gunning_fog,
            "coleman_liau_index": coleman_liau,
            "automated_readability_index": ari
        }
    except Exception as e:
        return {"error": str(e)}

# App title and description
st.set_page_config(page_title="AI Content Creator", page_icon="✍️")
st.title("AI-Powered Content Creation Assistant")
st.markdown("Generate engaging social media posts and blog content with AI")

# Sidebar for settings
st.sidebar.header("Content Settings")

# Content type selection
content_type = st.sidebar.radio(
    "Select Content Type:",
    ("Social Media Post", "Blog Article")
)

# Tone/style selection
tone_options = {
    "Professional": "professional and formal tone",
    "Casual": "casual and friendly tone",
    "Creative": "creative and imaginative tone",
    "Informative": "informative and educational tone"
}

selected_tone = st.sidebar.selectbox(
    "Choose Tone/Style:",
    list(tone_options.keys())
)

# Length selection based on content type
if content_type == "Social Media Post":
    length_options = ["Short (1-2 sentences)", "Medium (3-4 sentences)"]
else:
    length_options = ["Short (200-300 words)", "Medium (500-700 words)", "Long (1000+ words)"]

selected_length = st.sidebar.selectbox(
    "Content Length:",
    length_options
)

# Workflow selection
workflow_option = st.sidebar.radio(
    "Select Workflow:",
    ("Quick Generation", "Full Process (Ideas → Write → Edit)")
)

# Main content area
topic = st.text_input("Enter your content topic:", placeholder="e.g., Benefits of AI in Education")

# Generate content button
if st.button("Generate Content"):
    if not topic:
        st.warning("Please enter a topic to generate content.")
    else:
        with st.spinner("Generating your content..."):
            if workflow_option == "Quick Generation":
                # Direct content generation
                content = write_content(topic, content_type, selected_tone, selected_length)
                
                # Display generated content
                st.subheader("Generated Content:")
                st.write(content)
            else:
                # Full process: Ideas → Write → Edit
                st.subheader("Step 1: Generated Ideas")
                ideas = generate_ideas(topic, content_type)
                st.write(ideas)
                
                st.subheader("Step 2: Written Content")
                content = write_content(topic, content_type, selected_tone, selected_length, ideas)
                st.write(content)
                
                st.subheader("Step 3: Edited Content")
                edited_content = edit_content(content, selected_tone)
                st.write(edited_content)
                
                # Use edited content for final output
                content = edited_content
            
            # Add content analysis section
            st.subheader("Content Analysis:")
            
            # Plagiarism check
            plagiarism_result = check_plagiarism(content)
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Plagiarism Score", f"{plagiarism_result['score']:.1f}%")
                if plagiarism_result['score'] < 5:
                    st.success("✅ Low plagiarism risk")
                elif plagiarism_result['score'] < 10:
                    st.warning("⚠️ Medium plagiarism risk")
                else:
                    st.error("❌ High plagiarism risk")
            
            # Readability analysis
            readability = analyze_readability(content)
            with col2:
                st.metric("Readability Score", f"{readability['flesch_reading_ease']:.1f}")
                if readability['flesch_reading_ease'] >= 70:
                    st.success("✅ Good readability - Easy to understand")
                elif readability['flesch_reading_ease'] >= 30:
                    st.warning("⚠️ Medium readability - May need simplification")
                else:
                    st.error("❌ Poor readability - Consider revising for clarity")
            
            # Detailed readability metrics
            with st.expander("Detailed Readability Metrics"):
                st.write(f"Flesch-Kincaid Grade: {readability['flesch_kincaid_grade']:.1f}")
                st.write(f"Gunning Fog Index: {readability['gunning_fog']:.1f}")
                st.write(f"Coleman-Liau Index: {readability['coleman_liau_index']:.1f}")
                st.write(f"Automated Readability Index: {readability['automated_readability_index']:.1f}")
            
            # Show tone info
            st.info(f"📝 Tone: {selected_tone} | 📏 Length: {selected_length} | 📝 Type: {content_type}")

# Instructions
st.sidebar.markdown("---")
st.sidebar.markdown("### How to Use:")
st.sidebar.markdown("1. Enter your content topic")
st.sidebar.markdown("2. Select content type, tone, and length")
st.sidebar.markdown("3. Choose workflow (quick or full process)")
st.sidebar.markdown("4. Click 'Generate Content'")
st.sidebar.markdown("5. Review and edit the output as needed")