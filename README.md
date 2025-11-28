# AI-Powered Content Creation Assistant

An AI-powered content generator that creates social media posts and blog articles with customizable tone and style. Features agent workflows for idea generation, writing, and editing, along with plagiarism scoring and readability checks.

## Features

- **Multiple Content Types**: Generate social media posts or blog articles
- **Customizable Tone**: Choose from Professional, Casual, Creative, or Informative tones
- **Flexible Length Options**: Adjust content length based on your needs
- **Agent Workflows**: 
  - Quick Generation: Direct content creation
  - Full Process: Idea generation → Writing → Editing
- **Content Analysis**:
  - Plagiarism scoring
  - Readability checks (multiple metrics)
- **Streamlit Interface**: User-friendly web interface

## Deployment to Streamlit Cloud

1. Fork this repository to your GitHub account
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click "New app"
4. Select your forked repository
5. Set the main file as `app.py`
6. Click "Deploy!"

## Local Development

1. Clone this repository
2. Install requirements: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`
4. Access the app at http://localhost:8501

## How It Works

### Agent Workflows

1. **Idea Generation**: Creates creative ideas for your topic
2. **Writing**: Generates content based on your specifications and ideas
3. **Editing**: Refines the content for better clarity, flow, and engagement

### Content Analysis

- **Plagiarism Check**: Provides a plagiarism risk score
- **Readability Metrics**:
  - Flesch Reading Ease
  - Flesch-Kincaid Grade Level
  - Gunning Fog Index
  - Coleman-Liau Index
  - Automated Readability Index