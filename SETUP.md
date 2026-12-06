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

## Report an issue / feedback emails

The **Report an issue / feedback** button (top of every page) sends staff messages to a small Google Apps Script, which emails them to you. Any address works, including Outlook. Only signed-in Science staff can send, and each person can send at most 5 messages in 10 minutes.

1. Go to <https://script.google.com>, signed in with your school Google account, and click **New project**. Name it "Science Hub feedback".
2. Delete what's in `Code.gs` and paste in everything from `tools/feedback-email.gs`.
3. On the line `const REPORT_TO = "PUT-YOUR-EMAIL-HERE";`, put your email address between the quotes. Save.
4. Choose **testEmail** in the function menu at the top and click **Run**. Allow the permissions it asks for. A test email should arrive in your inbox (check Junk the first time).
5. Click **Deploy > New deployment**, choose type **Web app**, set **Execute as: Me** and **Who has access: Anyone**, then click **Deploy**. "Anyone" is needed because the hub is on GitHub; the script itself refuses anyone who isn't signed in to the hub as Science staff.
6. Copy the **Web app URL** (it ends in `/exec`).
7. Put the URL in `DEFAULT_REPORT_URL` in `index.html` (or, as an admin, paste it in **Staff access** under **Issue and feedback emails** and click **Save**).

If you change the script later, use **Deploy > Manage deployments > Edit > New version** so the URL stays the same.
