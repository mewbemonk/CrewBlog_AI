import streamlit as st
from crewai import Crew
from agents import research_agent, writer_agent
from tasks import research_task, write_task


# 🔹 Page config
st.set_page_config(page_title="AI Blog Generator", page_icon="🤖")

st.title("🤖 CrewAI Blog Generator")
st.write("Generate AI-powered blog using multi-agent system 🚀")


# 🔹 Input
topic = st.text_input("Enter Topic")


# 🔹 Button
if st.button("Generate"):

    if topic:

        with st.status("🤖 AI Agents are working...", expanded=True) as status:

            st.write("🔍 Research agent is collecting latest data...")

            # Crew setup
            crew = Crew(
                agents=[research_agent, writer_agent],
                tasks=[research_task, write_task],
                memory=True,
                cache=True
            )

            # Run crew
            result = crew.kickoff(inputs={"topic": topic})

            st.write("✍️ Writer agent is generating blog...")

            status.update(label="✅ Completed!", state="complete")

        # 🔹 Output
        st.success("Blog Generated Successfully 🎉")

        st.markdown("### 📄 Generated Blog")
        st.markdown(result)

        # 🔹 Optional: show raw output
        with st.expander("🔍 Show Raw Output"):
            st.write(result)

    else:
        st.warning("⚠️ Please enter a topic")