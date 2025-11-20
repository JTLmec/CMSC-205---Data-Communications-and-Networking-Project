import streamlit as st
import requests
import json
import os

#Render FastAPI URL
API_BASE = "https://cmsc205-remote-learning-platform.onrender.com"

#Cache function
#Unmodified
CACHE_DIR = "cache"
os.makedirs(CACHE_DIR, exist_ok=True)

CACHE_FILES = {
    "materials": os.path.join(CACHE_DIR, "materials.json"),
    "assignments": os.path.join(CACHE_DIR, "assignments.json"),
}

#Fetch function
def fetch_data(endpoint, cache_name):
    cache_path = CACHE_FILES[cache_name]
    try:
        res = requests.get(f"{API_BASE}/{endpoint}", timeout=5)
        if res.status_code == 200:
            data = res.json()
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return data
    except Exception:
        if os.path.exists(cache_path):
            with open(cache_path, "r", encoding="utf-8") as f:
                return json.load(f)
    return []


#UI
st.set_page_config(page_title="Remote Learning Platform", page_icon="🎓", layout="wide")
st.sidebar.title("📚 Menu")
page = st.sidebar.radio("Select",["🏠Home", "📖Materials", "📝Assignments", "📤Submission"])


#Home
if page == "🏠Home":
    st.title("🎓 Remote Learning Platform")
    st.write("Welcome to the Remote Learning Platform!")


#Materials Upload
elif page == "📖Materials":
    st.title("📖 Materials Upload")

    #title = st.text_input("Material Title")
    #description = st.text_area("Description (optional)")
    uploaded_file = st.file_uploader("Upload file", type=["pdf"])

    if st.button("Uplaod material"):
        #if not (title and uploaded_file):
        #    st.warning("Enter file name and upload a file.")
        #else:
            if uploaded_file is None:
                st.warning("Please upload a file.")
            else:
                #res = requests.post(f"{API_BASE}/materials/upload",files={"file": uploaded_file})
                try:
                    res = requests.post(f"{API_BASE}/materials/upload", files={"file": uploaded_file})

                    if res.status_code == 200:
                        st.success("Success! File uploaded.")
                        st.json(res.json())  #Return Supabase URL
                    else:
                        st.error(f"Failed. Status: {res.status_code}")
                        
                except Exception as e:
                    st.error(f"Error: {e}")


    st.write("---")
    st.subheader("📚 Uploaded Materials")

    materials = fetch_data("materials", "materials")
    if materials:
        for m in materials:
            st.write(f"### {m['title']}")
            st.write(m.get("description", ""))
            if m.get("file_url"):
                full_url = f"{API_BASE}{m['file_url']}"
                st.markdown(f"[📄 Download]({full_url})")
    else:
        st.info("No materials found.")



#Assignments view
#Unmodified
elif page == "📝Assignments":
    st.title("📝 Assignments")
    assignments = fetch_data("assignments", "assignments")
    if assignments:
        for a in assignments:
            st.subheader(a["title"])
            st.write(a.get("description", ""))
    else:
        st.warning("No assignments found")


#Submissions
#Unmodified
elif page == "📤Submission":
    st.title("📤 Submit Assignment")

    name = st.text_input("Enter your name")
    assignment_id = st.number_input("Assignment ID", min_value=1)
    uploaded_file = st.file_uploader("Upload submission", type=["pdf", "png", "jpg", "jpeg"])

    if st.button("Submit"):
        if not (name and uploaded_file):
            st.warning("Enter your name and upload a file")
        else:
            files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
            data = {"student_name": name, "assignment_id": assignment_id}

            try:
                res = requests.post(f"{API_BASE}/submissions/upload", data=data, files=files)
                if res.status_code == 200:
                    st.success("Submitted successfully!")
                else:
                    st.error(f"Failed: {res.text}")
            except Exception as e:
                st.error(f"Error: {e}")
