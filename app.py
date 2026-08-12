import streamlit as st
from datetime import datetime
from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from resume_parser import extract_text_from_pdf
from text_processor import clean_text
from tfidf_matcher import calculate_similarity
from skill_extractor import compare_skills
from score_calculator import calculate_final_score


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# ==================================================
# TITLE
# ==================================================

st.title("📄 AI Resume Analyzer & Job Matcher")

st.write(
    "Analyze your resume against a job description "
    "and discover your match score, skill gaps, and areas for improvement."
)


# ==================================================
# INPUT SECTION
# ==================================================

st.subheader("📥 Analyze Your Resume")

col1, col2 = st.columns(2)


# ==================================================
# RESUME UPLOAD
# ==================================================

with col1:

    st.markdown("### 📄 Upload Resume")

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success(
            f"✅ {uploaded_file.name} uploaded successfully"
        )


# ==================================================
# JOB DESCRIPTION
# ==================================================

with col2:

    st.markdown("### 💼 Job Description")

    job_description = st.text_area(
        "Paste the job description",
        height=220,
        placeholder="Paste the job description here..."
    )

    if job_description.strip():

        word_count = len(
            job_description.split()
        )

        st.caption(
            f"📝 {word_count} words"
        )


# ==================================================
# ANALYZE BUTTON
# ==================================================

st.write("")

analyze = st.button(
    "🚀 Analyze Resume",
    use_container_width=True
)


# ==================================================
# ANALYSIS
# ==================================================

if analyze:

    # --------------------------------------------------
    # VALIDATION
    # --------------------------------------------------

    if uploaded_file is None:

        st.warning(
            "⚠️ Please upload your resume first."
        )

        st.stop()


    if not job_description.strip():

        st.warning(
            "⚠️ Please enter a job description first."
        )

        st.stop()


    # --------------------------------------------------
    # PROCESSING
    # --------------------------------------------------

    with st.spinner(
        "🔍 Analyzing your resume..."
    ):

        # Extract resume text
        resume_text = extract_text_from_pdf(
            uploaded_file
        )

        # Clean resume
        cleaned_resume = clean_text(
            resume_text
        )

        # Clean job description
        cleaned_job = clean_text(
            job_description
        )

        # Calculate text similarity
        match_score = calculate_similarity(
            cleaned_resume,
            cleaned_job
        )

        # Compare skills
        matched_skills, missing_skills = compare_skills(
            cleaned_resume,
            cleaned_job
        )

        # Calculate final score
        final_score, skill_score = calculate_final_score(
            match_score,
            matched_skills,
            missing_skills
        )


    st.success(
        "✅ Resume analyzed successfully!"
    )


    # ==================================================
    # DYNAMIC MATCH STATUS
    # ==================================================

    if final_score >= 80:

        status = "🌟 Excellent Match"

        message = (
            "Your resume strongly aligns with this job."
        )

    elif final_score >= 65:

        status = "🟢 Good Match"

        message = (
            "Your resume has good alignment with this job."
        )

    elif final_score >= 50:

        status = "🟡 Moderate Match"

        message = (
            "Your resume partially matches the job requirements."
        )

    else:

        status = "🔴 Low Match"

        message = (
            "Your resume needs improvement for this particular role."
        )


    # ==================================================
    # MATCH SCORE
    # ==================================================

    st.subheader(
        "🎯 Resume–Job Match Score"
    )

    score_col1, score_col2 = st.columns(
        [1, 2]
    )


    with score_col1:

        st.metric(
            label="Overall Match",
            value=f"{final_score}%"
        )


    with score_col2:

        st.progress(
            min(
                final_score / 100,
                1.0
            )
        )

        st.write(
            f"**{status}**"
        )

        st.caption(
            message
        )


    # ==================================================
    # MATCH BREAKDOWN
    # ==================================================

    st.subheader(
        "📊 Match Breakdown"
    )

    metric1, metric2, metric3 = st.columns(3)


    with metric1:

        st.metric(
            label="🎯 Overall Match",
            value=f"{final_score}%"
        )

        st.progress(
            min(
                final_score / 100,
                1.0
            )
        )


    with metric2:

        st.metric(
            label="📝 Text Similarity",
            value=f"{match_score}%"
        )

        st.progress(
            min(
                match_score / 100,
                1.0
            )
        )


    with metric3:

        st.metric(
            label="🛠️ Skill Match",
            value=f"{skill_score}%"
        )

        st.progress(
            min(
                skill_score / 100,
                1.0
            )
        )


    # ==================================================
    # SKILL STATISTICS
    # ==================================================

    st.subheader(
        "🧠 Skills Analysis"
    )

    skill_stat1, skill_stat2 = st.columns(2)


    with skill_stat1:

        st.metric(
            label="✅ Skills Matched",
            value=len(matched_skills)
        )


    with skill_stat2:

        st.metric(
            label="❌ Skills Missing",
            value=len(missing_skills)
        )


    # ==================================================
    # SKILL DETAILS
    # ==================================================

    skill_col1, skill_col2 = st.columns(2)


    # --------------------------------------------------
    # MATCHED SKILLS
    # --------------------------------------------------

    with skill_col1:

        with st.expander(
            f"✅ Matched Skills ({len(matched_skills)})",
            expanded=True
        ):

            if matched_skills:

                for skill in matched_skills:

                    st.success(
                        f"✓ {skill.title()}"
                    )

            else:

                st.write(
                    "No matching skills found."
                )


    # --------------------------------------------------
    # MISSING SKILLS
    # --------------------------------------------------

    with skill_col2:

        with st.expander(
            f"❌ Missing Skills ({len(missing_skills)})",
            expanded=True
        ):

            if missing_skills:

                for skill in missing_skills:

                    st.error(
                        f"+ {skill.title()}"
                    )

            else:

                st.success(
                    "🎉 No missing skills!"
                )


    # ==================================================
    # SMART RESUME INSIGHT
    # ==================================================

    st.subheader(
        "💡 Resume Insight"
    )


    if skill_score > match_score:

        insight = (
            "Your technical skills align well with the job requirements. "
            "Your main opportunity is improving textual alignment."
        )


    elif match_score > skill_score:

        insight = (
            "Your resume wording aligns well with the job, "
            "but some required skills are missing."
        )


    else:

        insight = (
            "Your resume has a balanced match between skills "
            "and job-description content."
        )


    st.info(
        insight
    )


    # ==================================================
    # WHAT SHOULD YOU IMPROVE?
    # ==================================================

    st.subheader(
        "🚀 What Should You Improve?"
    )


    if skill_score < 60:

        recommendation = (
            "Focus on developing or highlighting more of "
            "the skills required by this job."
        )

        st.warning(
            recommendation
        )


    elif match_score < 60:

        recommendation = (
            "Your skills are relatively strong, but your resume "
            "has lower textual similarity with the job description. "
            "Consider using relevant keywords that accurately "
            "describe your existing experience."
        )

        st.warning(
            recommendation
        )


    elif final_score >= 80:

        recommendation = (
            "Your resume is strongly aligned with this job. "
            "Keep your skills and experience clearly presented."
        )

        st.success(
            recommendation
        )


    else:

        recommendation = (
            "Your resume is a good starting point. "
            "Review the missing skills and improve the areas "
            "with lower scores."
        )

        st.info(
            recommendation
        )


    # ==================================================
    # PDF REPORT FUNCTION
    # ==================================================

    def create_pdf_report():

        buffer = BytesIO()

        doc = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            rightMargin=40,
            leftMargin=40,
            topMargin=40,
            bottomMargin=40
        )

        styles = getSampleStyleSheet()


        # --------------------------------------------------
        # STYLES
        # --------------------------------------------------

        title_style = ParagraphStyle(
            "TitleStyle",
            parent=styles["Title"],
            alignment=TA_CENTER,
            fontSize=20,
            leading=25,
            spaceAfter=15
        )


        heading_style = ParagraphStyle(
            "HeadingStyle",
            parent=styles["Heading2"],
            fontSize=14,
            leading=18,
            spaceBefore=15,
            spaceAfter=8
        )


        normal_style = ParagraphStyle(
            "NormalStyle",
            parent=styles["BodyText"],
            fontSize=10,
            leading=15
        )


        story = []


        # --------------------------------------------------
        # TITLE
        # --------------------------------------------------

        story.append(
            Paragraph(
                "AI Resume Analyzer & Job Matcher",
                title_style
            )
        )


        story.append(
            Paragraph(
                "Resume Analysis Report",
                heading_style
            )
        )


        story.append(
            Paragraph(
                f"<b>Resume:</b> {uploaded_file.name}",
                normal_style
            )
        )


        story.append(
            Paragraph(
                f"<b>Analysis Date:</b> "
                f"{datetime.now().strftime('%d %B %Y, %I:%M %p')}",
                normal_style
            )
        )


        story.append(
            Spacer(1, 15)
        )


        # --------------------------------------------------
        # MATCH RESULTS
        # --------------------------------------------------

        story.append(
            Paragraph(
                "Match Results",
                heading_style
            )
        )


        score_data = [
            ["Metric", "Score"],
            ["Overall Match", f"{final_score}%"],
            ["Text Similarity", f"{match_score}%"],
            ["Skill Match", f"{skill_score}%"]
        ]


        score_table = Table(
            score_data,
            colWidths=[250, 150]
        )


        score_table.setStyle(
            TableStyle([
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.HexColor("#2563EB")
                ),
                (
                    "TEXTCOLOR",
                    (0, 0),
                    (-1, 0),
                    colors.white
                ),
                (
                    "FONTNAME",
                    (0, 0),
                    (-1, 0),
                    "Helvetica-Bold"
                ),
                (
                    "ALIGN",
                    (1, 0),
                    (-1, -1),
                    "CENTER"
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    colors.grey
                ),
                (
                    "BACKGROUND",
                    (0, 1),
                    (-1, -1),
                    colors.whitesmoke
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    8
                ),
                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    8
                )
            ])
        )


        story.append(
            score_table
        )


        story.append(
            Spacer(1, 15)
        )


        # --------------------------------------------------
        # MATCH STATUS
        # --------------------------------------------------

        story.append(
            Paragraph(
                f"<b>Match Status:</b> {status}",
                normal_style
            )
        )


        # --------------------------------------------------
        # MATCHED SKILLS
        # --------------------------------------------------

        story.append(
            Paragraph(
                f"Matched Skills ({len(matched_skills)})",
                heading_style
            )
        )


        if matched_skills:

            matched_text = "<br/>".join(
                f"✓ {skill.title()}"
                for skill in matched_skills
            )

            story.append(
                Paragraph(
                    matched_text,
                    normal_style
                )
            )

        else:

            story.append(
                Paragraph(
                    "No matching skills found.",
                    normal_style
                )
            )


        # --------------------------------------------------
        # MISSING SKILLS
        # --------------------------------------------------

        story.append(
            Paragraph(
                f"Missing Skills ({len(missing_skills)})",
                heading_style
            )
        )


        if missing_skills:

            missing_text = "<br/>".join(
                f"• {skill.title()}"
                for skill in missing_skills
            )

            story.append(
                Paragraph(
                    missing_text,
                    normal_style
                )
            )

        else:

            story.append(
                Paragraph(
                    "No missing skills.",
                    normal_style
                )
            )


        # --------------------------------------------------
        # INSIGHT
        # --------------------------------------------------

        story.append(
            Paragraph(
                "Resume Insight",
                heading_style
            )
        )


        story.append(
            Paragraph(
                insight,
                normal_style
            )
        )


        # --------------------------------------------------
        # RECOMMENDATION
        # --------------------------------------------------

        story.append(
            Paragraph(
                "Recommended Improvement",
                heading_style
            )
        )


        story.append(
            Paragraph(
                recommendation,
                normal_style
            )
        )


        # --------------------------------------------------
        # FOOTER
        # --------------------------------------------------

        story.append(
            Spacer(1, 25)
        )


        story.append(
            Paragraph(
                "Generated by AI Resume Analyzer & Job Matcher",
                normal_style
            )
        )


        # --------------------------------------------------
        # BUILD PDF
        # --------------------------------------------------

        doc.build(
            story
        )


        buffer.seek(0)

        return buffer.getvalue()


    # ==================================================
    # DOWNLOAD PDF REPORT
    # ==================================================

    st.subheader(
        "📥 Download Analysis Report"
    )


    pdf_file = create_pdf_report()


    st.download_button(
        label="📥 Download PDF Report",
        data=pdf_file,
        file_name="resume_analysis_report.pdf",
        mime="application/pdf",
        use_container_width=True
    )


    # ==================================================
    # RESUME DETAILS
    # ==================================================

    st.subheader(
        "📑 Resume Details"
    )


    with st.expander(
        "🔎 View Extracted Resume Text"
    ):

        st.text_area(
            "Extracted Resume",
            resume_text,
            height=400
        )


    with st.expander(
        "🧹 View Processed Resume Text"
    ):

        st.text_area(
            "Processed Resume",
            cleaned_resume,
            height=300
        )