import streamlit as st
import matplotlib.pyplot as plt

def show_force_diagrams():
    st.markdown('<h2 class="section-header">📊 Force Diagrams (Free Body Diagrams)</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="concept-box">
    <h3>What is a Force Diagram? 🎯</h3>
    <p>A <strong>force diagram</strong> (also called a free body diagram) is a picture that shows:</p>
    <ul>
        <li><strong>The object</strong> (usually drawn as a simple shape)</li>
        <li><strong>All forces acting on the object</strong> (drawn as arrows)</li>
        <li><strong>The direction and relative size</strong> of each force</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Step-by-step guide
    st.markdown("### 📝 How to Draw Force Diagrams")
    
    step = st.selectbox("Select a step:", [
        "Step 1: Draw the object",
        "Step 2: Identify all forces", 
        "Step 3: Draw force arrows",
        "Step 4: Label each force",
        "Step 5: Check your work"
    ])
    
    if step == "Step 1: Draw the object":
        st.markdown("""
        <div class="example-box">
        <h4>Step 1: Draw the Object 📦</h4>
        <ul>
            <li>Draw the object as a simple shape (box, circle, dot)</li>
            <li>Keep it simple - details don't matter!</li>
            <li>Place it in the center of your diagram</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
    elif step == "Step 2: Identify all forces":
        st.markdown("""
        <div class="example-box">
        <h4>Step 2: Identify ALL Forces 🔍</h4>
        <p>Ask yourself: "What is touching or pulling on this object?"</p>
        <ul>
            <li><strong>Gravity:</strong> Always pulls down (weight)</li>
            <li><strong>Normal force:</strong> From surfaces the object touches</li>
            <li><strong>Friction:</strong> Opposes motion along surfaces</li>
            <li><strong>Applied forces:</strong> Pushes, pulls, etc.</li>
            <li><strong>Tension:</strong> From ropes, strings, cables</li>
            <li><strong>Air resistance:</strong> Opposes motion through air</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
    elif step == "Step 3: Draw force arrows":
        st.markdown("""
        <div class="example-box">
        <h4>Step 3: Draw Force Arrows ➡️</h4>
        <ul>
            <li><strong>Start arrows FROM the object</strong></li>
            <li><strong>Point arrows in the direction the force acts</strong></li>
            <li><strong>Make arrow length proportional to force size</strong></li>
            <li><strong>Use straight lines with clear arrowheads</strong></li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
    elif step == "Step 4: Label each force":
        st.markdown("""
        <div class="example-box">
        <h4>Step 4: Label Each Force 🏷️</h4>
        <ul>
            <li><strong>Use clear, descriptive labels</strong></li>
            <li><strong>Include the magnitude if known</strong> (e.g., "50 N")</li>
            <li><strong>Common labels:</strong> Weight, Normal, Friction, Applied, Tension</li>
            <li><strong>Write labels near the arrows</strong></li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
    elif step == "Step 5: Check your work":
        st.markdown("""
        <div class="example-box">
        <h4>Step 5: Check Your Work ✅</h4>
        <ul>
            <li><strong>Did you include ALL forces?</strong></li>
            <li><strong>Are arrows pointing in the right direction?</strong></li>
            <li><strong>Are the arrow lengths reasonable?</strong></li>
            <li><strong>Is everything clearly labeled?</strong></li>
            <li><strong>Does the diagram make sense physically?</strong></li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Interactive force diagram builder
    st.markdown("### 🎨 Interactive Force Diagram Builder")
    
    scenario = st.selectbox("Choose a scenario:", [
        "Book on table (stationary)",
        "Box being pushed across floor",
        "Ball thrown upward",
        "Person in elevator going up"
    ])
    
    if scenario == "Book on table (stationary)":
        st.markdown("""
        **Scenario:** A book sitting motionless on a table
        
        **Forces present:**
        - **Weight (W):** 10 N downward (gravity pulls the book down)
        - **Normal force (N):** 10 N upward (table pushes up on book)
        
        **Analysis:**
        - Net force = 0 N (balanced forces)
        - Object remains at rest (Newton's First Law)
        """)
        
        # Create a simple force diagram
        fig, ax = plt.subplots(figsize=(6, 6))
        
        # Draw the book (rectangle)
        book = plt.Rectangle((-0.5, -0.3), 1, 0.6, color='brown', alpha=0.7)
        ax.add_patch(book)
        
        # Weight arrow (down)
        ax.arrow(0, -0.3, 0, -1, head_width=0.1, head_length=0.1, fc='red', ec='red', linewidth=2)
        ax.text(0.3, -0.8, 'Weight\n10 N', fontsize=12, ha='center', color='red')
        
        # Normal force arrow (up)
        ax.arrow(0, 0.3, 0, 1, head_width=0.1, head_length=0.1, fc='blue', ec='blue', linewidth=2)
        ax.text(0.3, 0.8, 'Normal\n10 N', fontsize=12, ha='center', color='blue')
        
        # Table
        ax.plot([-1.5, 1.5], [-0.4, -0.4], 'k-', linewidth=3)
        
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.set_title('Force Diagram: Book on Table')
        
        st.pyplot(fig)
        
    elif scenario == "Box being pushed across floor":
        st.markdown("""
        **Scenario:** A box being pushed across a floor at constant speed
        
        **Forces present:**
        - **Applied force (F_app):** 30 N rightward (person pushing)
        - **Friction (f):** 30 N leftward (floor resists motion)
        - **Weight (W):** 50 N downward (gravity)
        - **Normal force (N):** 50 N upward (floor supports box)
        
        **Analysis:**
        - Net horizontal force = 0 N (constant speed)
        - Net vertical force = 0 N (no vertical acceleration)
        """)
        
    # Add more scenarios and interactive elements as needed
    
    # Force diagram practice
    st.markdown("### 🧠 Practice: Identify the Forces")
    
    practice_scenario = st.radio("What forces act on a ball thrown straight up?", [
        "Only gravity (weight) downward",
        "Gravity downward, air resistance downward", 
        "Gravity downward, air resistance upward",
        "Applied force upward, gravity downward"
    ])
    
    if st.button("Check Answer"):
        # Corrected logic here:
        if practice_scenario == "Gravity downward, air resistance upward":
            st.success("✅ Correct! Once the ball leaves your hand, gravity pulls it down. Air resistance always opposes motion, so it acts upward while the ball is traveling upward.")
        else:
            st.error("❌ Incorrect. Remember, air resistance always opposes motion. What direction is the ball moving?")