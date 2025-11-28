# Deployment Guide

## Deploying to Streamlit Cloud

1. **Create a GitHub Repository**
   - Go to GitHub and create a new repository
   - Name it something like "ai-content-creator"
   - Don't initialize with a README

2. **Push Your Code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/yourusername/your-repo-name.git
   git push -u origin main
   ```

3. **Deploy to Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account
   - Click "New app"
   - Select your repository
   - Set the main file to `app.py`
   - Click "Deploy!"

## Deploying to Other Platforms

### Heroku
1. Create a `Procfile` with:
   ```
   web: streamlit run app.py
   ```
2. Deploy using Heroku CLI or GitHub integration

### AWS EC2
1. Launch an EC2 instance
2. Install Python and dependencies
3. Run the app with:
   ```bash
   streamlit run app.py --server.port 80
   ```

### Docker (Optional)
Create a Dockerfile if you want containerized deployment:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
```

## Notes
- The app is completely self-contained and doesn't require any API keys
- All content is generated locally using template-based approaches
- The app uses minimal external dependencies for easy deployment