# Program 6 – Deploy an Automated Build Pipeline using Docker Hub

| Credential | Value |
| --- | --- |
| GitHub username | `Anmol-Jain371` |
| Docker Hub username | `anmoldevops` (example — replace with your actual username) |
| Repository name | `program-6` |
| Image name | `program-6` |
| Password | Personal Access Token (PAT) |

---

## PART A — GitHub setup

### Step 1: Create a GitHub repository
Open [GitHub – New Repository](https://github.com/new):
- **Repository name:** `program-6`
- **Visibility:** Public
- **Add README:** No
- **Add .gitignore:** No
- **License:** None
- Click **Create repository**.

### Step 2: Generate a GitHub PAT
Open [GitHub Personal Access Tokens](https://github.com/settings/tokens) → **Generate new token → Generate new token (classic)**:
- **Note:** `DevOps Lab`
- **Expiration:** `7 days`
- **Scopes:** `repo`, `write:packages`, `read:packages`
- Click **Generate token** and copy it securely.

---

## PART B — Docker Hub setup

### Step 3: Create a Docker Hub account
Open [Docker Hub](https://hub.docker.com/) and sign in or create an account.

### Step 4: Create a Docker Hub repository
Go to **Repositories → Create repository**:
- **Repository name:** `program-6`
- **Visibility:** Public
- Click **Create**.

### Step 5: Generate Docker Hub PAT
Open [Docker Hub Personal Access Tokens](https://app.docker.com/settings/personal-access-tokens) → **Generate new token**:
- **Description:** `DevOps Lab`
- **Expiration:** `7 days`
- **Permissions:** `Read & Write`
- Generate and copy the token securely.

---

## PART C — Create the application

```bash
mkdir program-6
cd program-6
npm init -y
npm install express
```

Files: `index.js`, `Dockerfile`, `.gitignore`, `.dockerignore`.

---

## PART D — Build the Docker image

```bash
docker build -t program-6 .
docker images
```

---

## PART E — Push image to Docker Hub

```bash
docker login -u anmoldevops
# Paste your Docker Hub PAT when prompted

docker tag program-6 anmoldevops/program-6:latest
docker push anmoldevops/program-6:latest
```

Verify on Docker Hub under **program-6 → Tags** (`latest`).

---

## PART F — Push image to GitHub Container Registry (GHCR)

```bash
docker login ghcr.io -u Anmol-Jain371
# Paste your GitHub PAT when prompted

# Image tag must use a lowercase GitHub username
docker tag program-6 ghcr.io/anmol-jain371/program-6:latest
docker push ghcr.io/anmol-jain371/program-6:latest
```

Verify at `https://github.com/Anmol-Jain371?tab=packages`.

---

## PART G — Push source code to GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/Anmol-Jain371/program-6.git
git remote -v
git push -u origin main
```

---

## PART H — Run and verify the uploaded image (optional)

```bash
docker pull anmoldevops/program-6:latest
docker run -d --name container-6 -p 3006:3000 anmoldevops/program-6:latest
```

Open `http://localhost:3006` → `Hello from Docker Hub!`.
