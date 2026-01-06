# Deployment Guide

This guide will help you deploy the ELA Writing Analyser to various cloud platforms.

## Pre-Deployment Checklist

- [ ] All API keys are moved to environment variables (no hardcoded keys)
- [ ] `.env` file is in `.gitignore` (never commit API keys)
- [ ] `requirements.txt` is up to date
- [ ] All dependencies are listed in `requirements.txt`
- [ ] Test the app locally before deploying

## Deployment Platforms

### Streamlit Cloud (Recommended)

Streamlit Cloud is the easiest way to deploy Streamlit apps.

#### Steps:

1. **Push your code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/your-repo.git
   git push -u origin main
   ```

2. **Go to [Streamlit Cloud](https://share.streamlit.io/)**
   - Sign in with your GitHub account
   - Click "New app"
   - Select your repository and branch
   - Set the main file path: `app2.py`

3. **Configure Secrets**
   - In the Streamlit Cloud dashboard, go to "Settings" → "Secrets"
   - Add your API keys:
     ```toml
     OPENAI_API_KEY = "your-openai-api-key-here"
     GOOGLE_CLOUD_VISION_API_KEY = "your-google-cloud-vision-api-key-here"
     ```

4. **Deploy**
   - Click "Deploy"
   - Wait for the app to build and deploy
   - Your app will be available at `https://your-app-name.streamlit.app`

#### Streamlit Cloud Requirements:
- Free tier available
- Automatic HTTPS
- Automatic deployments on git push
- Built-in secrets management

---

### Heroku

#### Steps:

1. **Install Heroku CLI**
   ```bash
   # macOS
   brew tap heroku/brew && brew install heroku
   
   # Or download from: https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Create a Procfile**
   ```bash
   echo "web: streamlit run app2.py --server.port=\$PORT --server.address=0.0.0.0" > Procfile
   ```

3. **Create runtime.txt** (if not exists)
   ```bash
   echo "python-3.14.0" > runtime.txt
   ```

4. **Login and Create App**
   ```bash
   heroku login
   heroku create your-app-name
   ```

5. **Set Environment Variables**
   ```bash
   heroku config:set OPENAI_API_KEY=your-openai-api-key
   heroku config:set GOOGLE_CLOUD_VISION_API_KEY=your-google-cloud-vision-api-key
   ```

6. **Deploy**
   ```bash
   git push heroku main
   ```

---

### AWS (Elastic Beanstalk or EC2)

#### Using Elastic Beanstalk:

1. **Install EB CLI**
   ```bash
   pip install awsebcli
   ```

2. **Initialize EB**
   ```bash
   eb init -p python-3.14 streamlit-app
   eb create streamlit-env
   ```

3. **Set Environment Variables**
   ```bash
   eb setenv OPENAI_API_KEY=your-openai-api-key
   eb setenv GOOGLE_CLOUD_VISION_API_KEY=your-google-cloud-vision-api-key
   ```

4. **Deploy**
   ```bash
   eb deploy
   ```

---

### Docker Deployment

#### Create Dockerfile:

```dockerfile
FROM python:3.14-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run Streamlit
ENTRYPOINT ["streamlit", "run", "app2.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

#### Build and Run:

```bash
docker build -t ela-writing-analyzer .
docker run -p 8501:8501 \
  -e OPENAI_API_KEY=your-openai-api-key \
  -e GOOGLE_CLOUD_VISION_API_KEY=your-google-cloud-vision-api-key \
  ela-writing-analyzer
```

---

### Google Cloud Run

1. **Create Dockerfile** (see Docker section above)

2. **Build and Push**
   ```bash
   gcloud builds submit --tag gcr.io/PROJECT-ID/ela-writing-analyzer
   ```

3. **Deploy**
   ```bash
   gcloud run deploy ela-writing-analyzer \
     --image gcr.io/PROJECT-ID/ela-writing-analyzer \
     --platform managed \
     --region us-central1 \
     --set-env-vars OPENAI_API_KEY=your-key,GOOGLE_CLOUD_VISION_API_KEY=your-key
   ```

---

## Environment Variables

The app requires these environment variables:

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | OpenAI API key for GPT-5.1 access |
| `GOOGLE_CLOUD_VISION_API_KEY` | Yes | Google Cloud Vision API key for OCR |

### Setting Environment Variables:

**Streamlit Cloud:**
- Use the Secrets management in the dashboard

**Heroku:**
```bash
heroku config:set KEY=value
```

**AWS:**
```bash
eb setenv KEY=value
```

**Docker:**
```bash
docker run -e KEY=value ...
```

**Local (.env file):**
```bash
OPENAI_API_KEY=your-key
GOOGLE_CLOUD_VISION_API_KEY=your-key
```

---

## Security Best Practices

1. **Never commit API keys** to version control
2. **Use environment variables** or secrets management
3. **Enable HTTPS** for all deployments
4. **Rotate API keys** regularly
5. **Monitor API usage** to prevent abuse
6. **Set rate limits** if possible

---

## Troubleshooting

### App won't start
- Check that all environment variables are set
- Verify `requirements.txt` is complete
- Check logs for error messages

### API errors
- Verify API keys are correct
- Check API key has sufficient quota/credits
- Ensure API key has access to GPT-5.1

### OCR not working
- Verify Google Cloud Vision API key is set
- Check API key has Vision API enabled
- Verify billing is enabled on Google Cloud project

---

## Post-Deployment

1. **Test all features** on the deployed app
2. **Monitor logs** for errors
3. **Set up monitoring** (optional)
4. **Configure custom domain** (optional)
5. **Set up backups** for saved analyses (if using file storage)

---

## Support

For deployment issues, check:
- `TROUBLESHOOTING.md` - Common issues
- `GPT5_TROUBLESHOOTING.md` - GPT-5 specific issues
- Streamlit Cloud docs: https://docs.streamlit.io/streamlit-community-cloud

