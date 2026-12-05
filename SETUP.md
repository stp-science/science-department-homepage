# Setting up the shared database (Firebase, free plan)

Posts, events, feedback, practicals, PLD, enrichment posts with photos, and the hub's links are stored in Firebase on the free **Spark** plan. It needs no card and never charges: if it ever hit the free limits it would pause until the next day.

Only people on the hub's **staff list** can sign in. A school Google account alone is not enough, because students share the domain. The rules that enforce this are in [`firebase/firestore.rules`](firebase/firestore.rules).

You can create the Firebase project with any Google account, including a personal one. Staff still sign in with their school accounts.

1. **Create the project.** Go to https://console.firebase.google.com → **Create a project**, name it *stp-science-hub*, turn Google Analytics **off**, and create it. Stay on the free Spark plan.
2. **Add a web app.** On the project page click the **</>** (Web) icon, name it *Science Hub* (no Firebase Hosting), and click **Register app**. Copy the `firebaseConfig = { … }` block it shows.
3. **Turn on Google sign-in.** Go to **Build → Authentication → Get started → Sign-in method → Google → Enable**, choose a support email, and **Save**. Then open **Settings → Authorized domains → Add domain** and add `stp-science.github.io`.
4. **Create the database.** Go to **Build → Firestore Database → Create database**, pick the location **australia-southeast1 (Sydney)**, and start in **production mode**.
5. **Paste the rules.** In Firestore open the **Rules** tab, replace everything with the contents of `firebase/firestore.rules`, and click **Publish**.
6. **Make yourself admin.** In Firestore **Data**:
   - Click **Start collection**, use the ID `admins`, and set the **Document ID** to your school email in lower case, e.g. `name@stpeters.school.nz`.
   - Add one field, for example `role` = `HOF`, then **Save**.
   
   Admins can add and remove staff from inside the hub.
7. **Connect the site.** Paste the config from step 2 into `index.html` in place of `const FIREBASE_CONFIG = null;`, e.g. `const FIREBASE_CONFIG = { apiKey: "…", authDomain: "…", projectId: "…", storageBucket: "…", messagingSenderId: "…", appId: "…" };`. Then commit. The config is not secret: the rules decide who gets in.
8. **Add your staff.** Open the site, **Sign in with Google**, click **Staff access** (top right), and add each Science staff email.
9. **Load the calendar.** In **Staff access**, click **Upload calendar file** and choose the calendar file (`school-events.json`) you were sent. Only admins can do this.
