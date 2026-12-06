import { useState, useEffect } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";
const getStudentId = () => {
  try {
    const storedStudent = localStorage.getItem("placementMentorStudent");
    if (!storedStudent) return null;
    const student = JSON.parse(storedStudent);
    return student?.id || null;
  } catch (error) {
    console.error("Failed to read logged-in student:", error);
    return null;
  }
};


/* =========================
   AUTHENTICATION
========================= */

function Login({ onLogin, onShowRegister }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const submitLogin = async (event) => {
    event.preventDefault();

    if (!email.trim() || !password) {
      setError("Please enter your email and password.");
      return;
    }

    try {
      setLoading(true);
      setError("");

      const response = await fetch(
        `${API_URL}/api/auth/login`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            email: email.trim(),
            password
          })
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Invalid email or password."
        );
      }

      onLogin(data.student);
    } catch (error) {
      console.error(error);
      setError(error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-card">
        <div className="auth-logo">
          <h1>🤖 AI Mentor</h1>
          <p>Placement Assistant</p>
        </div>

        <h2>Welcome Back</h2>

        <p className="auth-subtitle">
          Login to continue your placement preparation.
        </p>

        {error && (
          <p className="error-message">❌ {error}</p>
        )}

        <form onSubmit={submitLogin}>
          <div className="input-group">
            <label>Email</label>
            <input
              type="email"
              placeholder="Enter your email"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              autoComplete="email"
            />
          </div>

          <div className="input-group">
            <label>Password</label>
            <input
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              autoComplete="current-password"
            />
          </div>

          <button
            type="submit"
            className="action-button auth-submit-button"
            disabled={loading}
          >
            {loading ? "Logging in..." : "🔐 Login"}
          </button>
        </form>

        <p className="auth-switch">
          Don't have an account?{" "}
          <button
            type="button"
            className="auth-link-button"
            onClick={onShowRegister}
          >
            Register
          </button>
        </p>
      </div>
    </div>
  );
}

function Register({ onRegister, onShowLogin }) {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [targetRole, setTargetRole] =
    useState("Software Developer");

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const submitRegister = async (event) => {
    event.preventDefault();

    if (!name.trim() || !email.trim() || !password) {
      setError("Please fill in all required fields.");
      return;
    }

    if (password.length < 6) {
      setError("Password must contain at least 6 characters.");
      return;
    }

    try {
      setLoading(true);
      setError("");
      setSuccess("");

      const response = await fetch(
        `${API_URL}/api/auth/register`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            name: name.trim(),
            email: email.trim(),
            password,
            target_role: targetRole
          })
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Registration failed."
        );
      }

      setSuccess("Registration successful! Logging you in...");
      onRegister(data.student || data );
    } catch (error) {
      console.error(error);
      setError(error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-card">
        <div className="auth-logo">
          <h1>🤖 AI Mentor</h1>
          <p>Placement Assistant</p>
        </div>

        <h2>Create Account</h2>

        <p className="auth-subtitle">
          Create your account to start your placement journey.
        </p>

        {error && (
          <p className="error-message">❌ {error}</p>
        )}

        {success && (
          <p className="success-message">✅ {success}</p>
        )}

        <form onSubmit={submitRegister}>
          <div className="input-group">
            <label>Full Name</label>
            <input
              type="text"
              placeholder="Enter your name"
              value={name}
              onChange={(event) => setName(event.target.value)}
              autoComplete="name"
            />
          </div>

          <div className="input-group">
            <label>Email</label>
            <input
              type="email"
              placeholder="Enter your email"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              autoComplete="email"
            />
          </div>

          <div className="input-group">
            <label>Password</label>
            <input
              type="password"
              placeholder="Create a password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              autoComplete="new-password"
            />
          </div>

          <div className="input-group">
            <label>Target Role</label>
            <select
              value={targetRole}
              onChange={(event) => setTargetRole(event.target.value)}
            >
              <option value="Software Developer">
                Software Developer
              </option>
              <option value="Full Stack Developer">
                Full Stack Developer
              </option>
              <option value="Frontend Developer">
                Frontend Developer
              </option>
              <option value="Backend Developer">
                Backend Developer
              </option>
              <option value="Data Analyst">
                Data Analyst
              </option>
              <option value="Data Scientist">
                Data Scientist
              </option>
              <option value="AI/ML Engineer">
                AI/ML Engineer
              </option>
            </select>
          </div>

          <button
            type="submit"
            className="action-button auth-submit-button"
            disabled={loading}
          >
            {loading ? "Creating Account..." : "🚀 Create Account"}
          </button>
        </form>

        <p className="auth-switch">
          Already have an account?{" "}
          <button
            type="button"
            className="auth-link-button"
            onClick={onShowLogin}
          >
            Login
          </button>
        </p>
      </div>
    </div>
  );
}


/* =========================
   MAIN APP
========================= */

function App() {

  const [activePage, setActivePage] = useState("Dashboard");

  const [assessmentData, setAssessmentData] =
    useState(null);

  const [student, setStudent] = useState(() => {
    try {
      const storedStudent = localStorage.getItem(
        "placementMentorStudent"
      );
      return storedStudent
        ? JSON.parse(storedStudent)
        : null;
    } catch (error) {
      console.error("Failed to restore student session:", error);
      return null;
    }
  });

  const [authPage, setAuthPage] = useState("login");

  const handleLogin = (studentData) => {
    localStorage.setItem(
      "placementMentorStudent",
      JSON.stringify(studentData)
    );
    setStudent(studentData);
    setActivePage("Dashboard");
    setAssessmentData(null);
  };

  const handleLogout = () => {
    localStorage.removeItem("placementMentorStudent");
    setStudent(null);
    setAssessmentData(null);
    setActivePage("Dashboard");
    setAuthPage("login");
  };


  if (!student) {
    return authPage === "register" ? (
      <Register
        onRegister={handleLogin}
        onShowLogin={() => setAuthPage("login")}
      />
    ) : (
      <Login
        onLogin={handleLogin}
        onShowRegister={() => setAuthPage("register")}
      />
    );
  }

  const renderPage = () => {

    switch (activePage) {

      case "Dashboard":
        return (
          <Dashboard
            assessmentData={assessmentData}
          />
        );

      case "Assessment":
        return (
          <Assessment
            onAssessmentComplete={(data) => {
              setAssessmentData(data);
              setActivePage("Study Plan");
            }}
          />
        );

      case "Study Plan":
        return (
          <StudyPlan
            assessmentData={assessmentData}
          />
        );

      case "Progress":
        return <Progress />;

      case "Practice":
        return <Practice />;

      case "Placement Test":
        return <PlacementTest />;

      default:
        return (
          <Dashboard
            assessmentData={assessmentData}
          />
        );

    }

  };


  return (

    <div className="app">

      {/* SIDEBAR */}

      <aside className="sidebar">

        <div className="logo">

          <h2>AI Mentor</h2>

          <p>Placement Assistant</p>

        </div>


        <nav className="nav-menu">

          <button
            className={`nav-item ${
              activePage === "Dashboard"
                ? "active"
                : ""
            }`}
            onClick={() =>
              setActivePage("Dashboard")
            }
          >
            🏠 Dashboard
          </button>


          <button
            className={`nav-item ${
              activePage === "Assessment"
                ? "active"
                : ""
            }`}
            onClick={() =>
              setActivePage("Assessment")
            }
          >
            📝 Assessment
          </button>


          <button
            className={`nav-item ${
              activePage === "Study Plan"
                ? "active"
                : ""
            }`}
            onClick={() =>
              setActivePage("Study Plan")
            }
          >
            📚 Study Plan
          </button>


          <button
            className={`nav-item ${
              activePage === "Progress"
                ? "active"
                : ""
            }`}
            onClick={() =>
              setActivePage("Progress")
            }
          >
            📈 Progress
          </button>


          <button
            className={`nav-item ${
              activePage === "Practice"
                ? "active"
                : ""
            }`}
            onClick={() =>
              setActivePage("Practice")
            }
          >
            💻 Practice
          </button>


          <button
            className={`nav-item ${
              activePage === "Placement Test"
                ? "active"
                : ""
            }`}
            onClick={() =>
              setActivePage("Placement Test")
            }
          >
            🧪 Placement Test
          </button>

        </nav>

        <div className="sidebar-user">
          <div className="sidebar-user-name">
            👤 {student?.name || "Student"}
          </div>

          <div className="sidebar-user-email">
            {student?.email || ""}
          </div>

          <button
            className="logout-button"
            onClick={handleLogout}
          >
            🚪 Logout
          </button>
        </div>

      </aside>


      {/* MAIN CONTENT */}

      <main className="main-content">

        {renderPage()}

      </main>

    </div>

  );

}


/* =========================
   DASHBOARD
========================= */

/* =========================
   GAMIFIED DASHBOARD
========================= */

function Dashboard({ assessmentData }) {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadTasks();
  }, []);

  const loadTasks = async () => {
    try {
      setLoading(true);

      const response = await fetch(
        `${API_URL}/api/study-tasks/${getStudentId()}`
      );

      if (!response.ok) {
        throw new Error("Failed to load tasks");
      }

      const data = await response.json();

      setTasks(data.tasks || []);
    } catch (error) {
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  /* =========================
     TASK PROGRESS
  ========================= */

  const completedTasks = tasks.filter(
    (task) => task.completed
  ).length;

  const totalTasks = tasks.length;

  const progressPercentage =
    totalTasks > 0
      ? Math.round((completedTasks / totalTasks) * 100)
      : 0;

  /* =========================
     GAMIFICATION
  ========================= */

  // Each completed task gives 50 XP
  const xp = completedTasks * 50;

  // Level increases every 250 XP
  const level = Math.floor(xp / 250) + 1;

  const xpForCurrentLevel = xp % 250;

  const levelProgress = Math.min(
    Math.round((xpForCurrentLevel / 250) * 100),
    100
  );

  const levelNames = [
    "Beginner",
    "Learner",
    "Skilled",
    "Advanced",
    "Placement Ready"
  ];

  const levelName =
    levelNames[Math.min(level - 1, levelNames.length - 1)];

  /* =========================
     ACHIEVEMENTS
  ========================= */

  const achievements = [
    {
      icon: "🎯",
      title: "First Step",
      description: "Complete your first task",
      unlocked: completedTasks >= 1
    },
    {
      icon: "🔥",
      title: "Getting Started",
      description: "Complete 3 tasks",
      unlocked: completedTasks >= 3
    },
    {
      icon: "🧠",
      title: "Knowledge Builder",
      description: "Complete 5 tasks",
      unlocked: completedTasks >= 5
    },
    {
      icon: "🚀",
      title: "Placement Ready",
      description: "Complete all tasks",
      unlocked:
        totalTasks > 0 &&
        completedTasks === totalTasks
    }
  ];

  /* =========================
     WEAK / STRONG AREAS
  ========================= */

  const weakAreas =
    assessmentData?.weak_areas || [];

  const strongAreas =
    assessmentData?.strong_areas || [];

  /* =========================
     STUDENT INFO
  ========================= */

  let studentName = "Student";
  let studentInitial = "S";

  try {
    const storedStudent = JSON.parse(
      localStorage.getItem(
        "placementMentorStudent"
      ) || "null"
    );

    studentName =
      storedStudent?.name || "Student";

    studentInitial =
      storedStudent?.name
        ?.charAt(0)
        ?.toUpperCase() || "S";
  } catch {
    studentName = "Student";
    studentInitial = "S";
  }

  /* =========================
     DAILY MISSIONS
  ========================= */

  const missions = [
    {
      icon: "🧠",
      title: "Complete a Study Task",
      reward: "+50 XP",
      completed: completedTasks >= 1
    },
    {
      icon: "📚",
      title: "Complete 3 Study Tasks",
      reward: "+100 XP",
      completed: completedTasks >= 3
    },
    {
      icon: "🎯",
      title: "Reach 50% Progress",
      reward: "+150 XP",
      completed: progressPercentage >= 50
    }
  ];

  return (
    <div className="page gamified-dashboard">

      {/* =========================
          WELCOME HEADER
      ========================= */}

      <header className="header gamified-header">

        <div>
          <div className="welcome-badge">
            ✨ Placement Journey
          </div>

          <h1>
            Welcome back, {studentName}! 👋
          </h1>

          <p>
            Keep learning, complete missions,
            and level up your placement skills.
          </p>
        </div>

        <div className="profile">
          <span>{studentName}</span>

          <div className="avatar">
            {studentInitial}
          </div>
        </div>

      </header>


      {/* =========================
          XP / LEVEL HERO
      ========================= */}

      <section className="gamification-hero">

        <div className="level-section">

          <div className="level-icon">
            ⭐
          </div>

          <div className="level-info">

            <div className="level-top-row">
              <div>
                <span className="level-label">
                  LEVEL {level}
                </span>

                <h2>
                  {levelName}
                </h2>
              </div>

              <div className="xp-value">
                <strong>{xp}</strong>
                <span> XP</span>
              </div>
            </div>

            <div className="xp-progress-container">

              <div className="xp-progress-bar">
                <div
                  className="xp-progress-fill"
                  style={{
                    width: `${levelProgress}%`
                  }}
                />
              </div>

            </div>

            <p className="xp-caption">
              {xpForCurrentLevel} / 250 XP
              {" "}to next level
            </p>

          </div>

        </div>

        <div className="streak-card">

          <div className="streak-icon">
            🔥
          </div>

          <div>
            <span>Current Streak</span>
            <strong>7 Days</strong>
            <small>Keep it going!</small>
          </div>

        </div>

      </section>


      {/* =========================
          STATS
      ========================= */}

      <section className="stats gamified-stats">

        <div className="stat-card gamified-stat-card">

          <div className="stat-icon">
            📈
          </div>

          <div>
            <p>Overall Progress</p>

            <h2>
              {progressPercentage}%
            </h2>
          </div>

        </div>


        <div className="stat-card gamified-stat-card">

          <div className="stat-icon">
            📝
          </div>

          <div>
            <p>Assessment Score</p>

            <h2>
              {assessmentData
                ? `${assessmentData.overall_score}%`
                : "N/A"}
            </h2>
          </div>

        </div>


        <div className="stat-card gamified-stat-card">

          <div className="stat-icon">
            ⭐
          </div>

          <div>
            <p>Total XP</p>

            <h2>
              {xp}
            </h2>
          </div>

        </div>


        <div className="stat-card gamified-stat-card">

          <div className="stat-icon">
            🎯
          </div>

          <div>
            <p>Tasks Completed</p>

            <h2>
              {completedTasks}/{totalTasks}
            </h2>
          </div>

        </div>

      </section>


      {/* =========================
          DAILY MISSIONS
      ========================= */}

      <section className="dashboard-grid">

        <div className="missions-card">

          <div className="section-heading">

            <div>
              <span className="section-eyebrow">
                DAILY CHALLENGE
              </span>

              <h2>
                🎯 Today's Missions
              </h2>
            </div>

            <span className="mission-count">
              {
                missions.filter(
                  (mission) => mission.completed
                ).length
              } / {missions.length}
            </span>

          </div>


          <div className="missions-list">

            {missions.map(
              (mission, index) => (

                <div
                  key={index}
                  className={`mission-item ${
                    mission.completed
                      ? "mission-completed"
                      : ""
                  }`}
                >

                  <div className="mission-icon">
                    {mission.icon}
                  </div>

                  <div className="mission-content">

                    <h3>
                      {mission.title}
                    </h3>

                    <span>
                      Reward: {mission.reward}
                    </span>

                  </div>

                  <div className="mission-status">

                    {mission.completed
                      ? "✅"
                      : "○"}

                  </div>

                </div>

              )
            )}

          </div>

        </div>


        {/* =========================
            QUICK PROGRESS
        ========================= */}

        <div className="quick-progress-card">

          <span className="section-eyebrow">
            YOUR JOURNEY
          </span>

          <h2>
            📊 Preparation Progress
          </h2>

          <div className="circular-progress">

            <div
              className="circular-progress-inner"
              style={{
                "--progress":
                  `${progressPercentage * 3.6}deg`
              }}
            >
              <strong>
                {progressPercentage}%
              </strong>

              <span>
                Complete
              </span>
            </div>

          </div>

          <p>
            {completedTasks === 0
              ? "Start your first task and begin your journey!"
              : completedTasks === totalTasks &&
                totalTasks > 0
              ? "Amazing! You completed your entire study plan! 🚀"
              : `${totalTasks - completedTasks} task(s) remaining`}
          </p>

        </div>

      </section>


      {/* =========================
          PERFORMANCE
      ========================= */}

      <section className="performance-section">

        <div className="performance-card gamified-performance">

          <div className="section-heading">

            <div>
              <span className="section-eyebrow">
                SKILL ANALYSIS
              </span>

              <h2>
                🧠 Your Skills
              </h2>
            </div>

          </div>


          <div className="area">

            <h3>
              💪 Strong Areas
            </h3>

            <div className="tags">

              {strongAreas.length > 0
                ? strongAreas.map(
                    (area, index) => (
                      <span
                        key={index}
                        className="skill-tag strong-tag"
                      >
                        ✓ {area}
                      </span>
                    )
                  )
                : (
                  <p>
                    Complete an assessment
                    to discover your strengths.
                  </p>
                )}

            </div>

          </div>


          <div className="area">

            <h3>
              ⚠️ Focus Areas
            </h3>

            <div className="tags">

              {weakAreas.length > 0
                ? weakAreas.map(
                    (area, index) => (
                      <span
                        key={index}
                        className="skill-tag weak-tag"
                      >
                        🎯 {area}
                      </span>
                    )
                  )
                : (
                  <p>
                    Your improvement areas
                    will appear here.
                  </p>
                )}

            </div>

          </div>

        </div>


        {/* =========================
            ACHIEVEMENTS
        ========================= */}

        <div className="achievements-card">

          <div className="section-heading">

            <div>
              <span className="section-eyebrow">
                REWARDS
              </span>

              <h2>
                🏆 Achievements
              </h2>
            </div>

          </div>


          <div className="achievement-list">

            {achievements.map(
              (achievement, index) => (

                <div
                  key={index}
                  className={`achievement-item ${
                    achievement.unlocked
                      ? "achievement-unlocked"
                      : "achievement-locked"
                  }`}
                >

                  <div className="achievement-icon">
                    {achievement.icon}
                  </div>

                  <div>

                    <h3>
                      {achievement.title}
                    </h3>

                    <p>
                      {achievement.description}
                    </p>

                  </div>

                  <span className="achievement-state">
                    {achievement.unlocked
                      ? "✓"
                      : "🔒"}
                  </span>

                </div>

              )
            )}

          </div>

        </div>

      </section>


      {/* =========================
          RECENT STUDY TASKS
      ========================= */}

      <section className="study-card gamified-study-card">

        <div className="section-heading">

          <div>
            <span className="section-eyebrow">
              KEEP GOING
            </span>

            <h2>
              📚 Recent Study Tasks
            </h2>
          </div>

          <span className="task-progress-label">
            {completedTasks}/{totalTasks}
          </span>

        </div>


        {loading ? (

          <div className="dashboard-loading">
            <div className="loading-spinner"></div>
            <p>Loading your missions...</p>
          </div>

        ) : tasks.length === 0 ? (

          <div className="empty-dashboard-state">

            <div className="empty-icon">
              🚀
            </div>

            <h3>
              Your adventure starts here!
            </h3>

            <p>
              Complete your assessment and
              generate an AI study plan to
              unlock your missions.
            </p>

          </div>

        ) : (

          <div className="dashboard-task-list">

            {tasks.slice(0, 5).map(
              (task) => (

                <div
                  className={`dashboard-task ${
                    task.completed
                      ? "dashboard-task-completed"
                      : ""
                  }`}
                  key={task.id}
                >

                  <div className="task-check">
                    {task.completed
                      ? "✓"
                      : "○"}
                  </div>

                  <div className="dashboard-task-info">

                    <h3>
                      {task.subject}
                    </h3>

                    <p>
                      {task.task}
                    </p>

                  </div>

                  <div className="task-reward">
                    +50 XP
                  </div>

                </div>

              )
            )}

          </div>

        )}

      </section>

    </div>
  );
}

/* =========================
   ASSESSMENT PAGE
========================= */

function Assessment({
  onAssessmentComplete
}) {

  const [questions, setQuestions] =
    useState([]);

  const [loading, setLoading] =
    useState(false);

  const [selectedAnswers,
    setSelectedAnswers] =
    useState({});

  const [submitted,
    setSubmitted] =
    useState(false);

  const [result,
    setResult] =
    useState(null);


  /* LOAD QUESTIONS */

  const loadQuestions =
    async () => {

      try {

        setLoading(true);

        setSubmitted(false);

        setResult(null);

        setSelectedAnswers({});


        const response =
          await fetch(
            `${API_URL}/assessment/questions`
          );


        if (!response.ok) {

          throw new Error(
            "Failed to load questions"
          );

        }


        const data =
          await response.json();


        setQuestions(data);

      }

      catch (error) {

        console.error(error);

        alert(
          "Could not connect to backend"
        );

      }

      finally {

        setLoading(false);

      }

    };


  /* SELECT ANSWER */

  const selectAnswer = (
    questionIndex,
    answer
  ) => {

    if (submitted) {

      return;

    }


    setSelectedAnswers({

      ...selectedAnswers,

      [questionIndex]:
        answer

    });

  };


  /* SUBMIT ASSESSMENT */

  const submitAssessment =
    async () => {

      if (
        questions.length === 0
      ) {

        alert(
          "Please load the assessment questions first."
        );

        return;

      }


      if (

        Object.keys(
          selectedAnswers
        ).length

        <

        questions.length

      ) {

        const confirmSubmit =
          window.confirm(

            "You have not answered all questions. Submit anyway?"

          );


        if (!confirmSubmit) {

          return;

        }

      }


      const topicStats = {};


      questions.forEach(
        (
          question,
          index
        ) => {

          const topic =
            question.topic;


          if (!topicStats[topic]) {

            topicStats[topic] = {

              correct: 0,

              total: 0

            };

          }


          topicStats[topic]
            .total += 1;


          const selectedAnswer =
            selectedAnswers[index];


          if (

            selectedAnswer &&

            selectedAnswer
              .trim()
              .toLowerCase()

            ===

            question
              .correct_answer
              .trim()
              .toLowerCase()

          ) {

            topicStats[topic]
              .correct += 1;

          }

        }
      );


      const scores = {};


      Object.keys(
        topicStats
      ).forEach(
        (topic) => {

          const data =
            topicStats[topic];


          scores[topic] =

            Math.round(

              (
                data.correct /
                data.total
              )

              *

              100

            );

        }
      );


      let correctAnswers = 0;


      questions.forEach(
        (
          question,
          index
        ) => {

          if (

            selectedAnswers[index] &&

            selectedAnswers[index]
              .trim()
              .toLowerCase()

            ===

            question
              .correct_answer
              .trim()
              .toLowerCase()

          ) {

            correctAnswers += 1;

          }

        }
      );


      const overallScore =

        Math.round(

          (
            correctAnswers /
            questions.length
          )

          *

          100

        );


      const strongAreas = [];

      const weakAreas = [];

      const moderateAreas = [];


      Object.entries(
        scores
      ).forEach(
        (
          [
            topic,
            score
          ]
        ) => {

          if (
            score >= 70
          ) {

            strongAreas.push(
              topic
            );

          }

          else if (
            score < 50
          ) {

            weakAreas.push(
              topic
            );

          }

          else {

            moderateAreas.push(
              topic
            );

          }

        }
      );


      try {

        const response =
          await fetch(

            `${API_URL}/api/assessment/plan`,

            {

              method: "POST",

              headers: {

                "Content-Type":
                  "application/json"

              },

              body:

                JSON.stringify({

                  student_id:
                    getStudentId(),

                  scores:
                    scores

                })

            }

          );


        let backendResult =
          null;


        if (response.ok) {

          backendResult =
            await response.json();

        }


        const assessmentResult = {

          study_plan:
            backendResult?.study_plan || [],

          workflow:
            backendResult?.workflow || null,

          practice:
            backendResult?.practice || null,

          progress:
            backendResult?.progress || null,

          student_id:
            getStudentId(),

          scores:
            scores,

          overall_score:
            overallScore,

          correct_answers:
            correctAnswers,

          total_questions:
            questions.length,

          strong_areas:

            backendResult?.strong_areas

            ||

            strongAreas,

          weak_areas:

            backendResult?.weak_areas

            ||

            weakAreas,

          moderate_areas:

            backendResult?.moderate_areas

            ||

            moderateAreas,

          recommendation:

            backendResult?.recommendation

            ||

            "Assessment completed successfully."

        };


        setResult(
          assessmentResult
        );


        onAssessmentComplete(
          assessmentResult
        );


        setSubmitted(true);

      }

      catch (error) {

        console.error(error);


        const assessmentResult = {

          student_id:
            getStudentId(),

          scores:
            scores,

          overall_score:
            overallScore,

          correct_answers:
            correctAnswers,

          total_questions:
            questions.length,

          strong_areas:
            strongAreas,

          weak_areas:
            weakAreas,

          moderate_areas:
            moderateAreas,

          recommendation:
            "Assessment completed."

        };


        setResult(
          assessmentResult
        );


        onAssessmentComplete(
          assessmentResult
        );


        setSubmitted(true);

      }

    };


  return (

    <div className="page">

      <h1>
        📝 Assessment
      </h1>


      <p>

        Test your technical knowledge
        and evaluate your skills.

      </p>


      <button
        className="action-button"
        onClick={loadQuestions}
      >

        Load Assessment Questions

      </button>


      {loading && (

        <p>
          Loading questions...
        </p>

      )}


      <div className="questions-container">

        {

          questions.map(

            (
              question,
              index
            ) => (

              <div
                className="question-card"
                key={index}
              >

                <h3>

                  Question
                  {" "}
                  {index + 1}

                </h3>


                <p
                  className="question-text"
                >

                  {question.question}

                </p>


                <div
                  className="options"
                >

                  {

                    question.options.map(

                      (
                        option,
                        optionIndex
                      ) => {

                        const isSelected =

                          selectedAnswers[index]

                          ===

                          option;


                        const isCorrect =

                          option

                          ===

                          question.correct_answer;


                        let optionClass =
                          "option-button";


                        if (
                          isSelected &&
                          !submitted
                        ) {

                          optionClass +=
                            " selected-option";

                        }


                        if (submitted) {

                          if (isCorrect) {

                            optionClass +=
                              " correct-option";

                          }

                          else if (
                            isSelected
                          ) {

                            optionClass +=
                              " incorrect-option";

                          }

                        }


                        return (

                          <button

                            key={
                              optionIndex
                            }

                            className={
                              optionClass
                            }

                            onClick={() =>

                              selectAnswer(
                                index,
                                option
                              )

                            }

                            disabled={
                              submitted
                            }

                          >

                            {option}

                          </button>

                        );

                      }

                    )

                  }

                </div>


                {submitted && (

                  <div
                    className="answer-result"
                  >

                    {

                      selectedAnswers[index]

                        ?

                        (

                          selectedAnswers[index]

                          ===

                          question.correct_answer

                            ?

                            (

                              <p
                                className="correct-text"
                              >

                                ✅ Correct Answer!

                              </p>

                            )

                            :

                            (

                              <div>

                                <p
                                  className="incorrect-text"
                                >

                                  ❌ Incorrect Answer

                                </p>


                                <p>

                                  <strong>

                                    Correct Answer:

                                  </strong>

                                  {" "}

                                  {
                                    question.correct_answer
                                  }

                                </p>

                              </div>

                            )

                        )

                        :

                        (

                          <div>

                            <p
                              className="incorrect-text"
                            >

                              ❌ Not Answered

                            </p>


                            <p>

                              <strong>

                                Correct Answer:

                              </strong>

                              {" "}

                              {
                                question.correct_answer
                              }

                            </p>

                          </div>

                        )

                    }

                  </div>

                )}


                <div
                  className="question-info"
                >

                  <span>

                    📚
                    {" "}
                    {question.topic}

                  </span>


                  <span>

                    🎯
                    {" "}
                    {question.difficulty}

                  </span>

                </div>

              </div>

            )

          )

        }

      </div>


      {

        questions.length > 0

        &&

        !submitted

        &&

        (

          <div
            className="assessment-summary"
          >

            <h3>

              Answered Questions:

              {" "}

              {
                Object.keys(
                  selectedAnswers
                ).length
              }

              {" / "}

              {
                questions.length
              }

            </h3>


            <button

              className="submit-button"

              onClick={
                submitAssessment
              }

            >

              Submit Assessment

            </button>

          </div>

        )

      }


      {result && (

        <div
          className="result-card"
        >

          <h2>

            🎉 Assessment Result

          </h2>


          <h3>

            Overall Score:

            {" "}

            {
              result.overall_score
            }%

          </h3>


          <p>

            Correct Answers:

            {" "}

            {
              result.correct_answers
            }

            {" / "}

            {
              result.total_questions
            }

          </p>


          <div
            className="result-section"
          >

            <h3>

              💪 Strong Areas

            </h3>


            <div
              className="tags"
            >

              {

                result.strong_areas.length > 0

                  ?

                  result.strong_areas.map(

                    (
                      area,
                      index
                    ) => (

                      <span
                        key={index}
                      >

                        {area}

                      </span>

                    )

                  )

                  :

                  <p>
                    None
                  </p>

              }

            </div>

          </div>


          <div
            className="result-section"
          >

            <h3>

              ⚠️ Areas to Improve

            </h3>


            <div
              className="tags"
            >

              {

                result.weak_areas.length > 0

                  ?

                  result.weak_areas.map(

                    (
                      area,
                      index
                    ) => (

                      <span
                        key={index}
                      >

                        {area}

                      </span>

                    )

                  )

                  :

                  <p>
                    None
                  </p>

              }

            </div>

          </div>


          <div
            className="result-section"
          >

            <h3>

              📊 Moderate Areas

            </h3>


            <div
              className="tags"
            >

              {

                result.moderate_areas.map(

                  (
                    area,
                    index
                  ) => (

                    <span
                      key={index}
                    >

                      {area}

                    </span>

                  )

                )

              }

            </div>

          </div>


          <div
            className="recommendation"
          >

            <h3>

              🤖 AI Recommendation

            </h3>


            <p>

              {
                result.recommendation
              }

            </p>

          </div>

        </div>

      )}

    </div>

  );

}


/* =========================
   STUDY PLAN
========================= */

function StudyPlan({
  assessmentData
}) {

  const [studyPlan,
    setStudyPlan] =
    useState(null);

  const [tasks,
    setTasks] =
    useState([]);

  const [loading,
    setLoading] =
    useState(false);

  const [error,
    setError] =
    useState("");

  const [message,
    setMessage] =
    useState("");


  useEffect(() => {

    loadStudyTasks();

  }, []);


  /* LOAD TASKS */

  const loadStudyTasks =
    async () => {

      try {

        const response =
          await fetch(

            `${API_URL}/api/study-tasks/${getStudentId()}`

          );


        if (!response.ok) {

          throw new Error(
            "Failed to load study tasks"
          );

        }


        const data =
          await response.json();


        setTasks(
          data.tasks || []
        );

      }

      catch (error) {

        console.error(error);

      }

    };


  /* GENERATE STUDY PLAN */

  const generateStudyPlan =
    async () => {

      if (!assessmentData) {

        setError(
          "Please complete the Assessment first."
        );

        return;

      }


      try {

        setLoading(true);

        setError("");

        setMessage("");


        const response =
          await fetch(

            `${API_URL}/api/assessment/plan`,

            {

              method: "POST",

              headers: {

                "Content-Type":
                  "application/json"

              },

              body:

                JSON.stringify({

                  student_id:

                    assessmentData.student_id,

                  scores:

                    assessmentData.scores

                })

            }

          );


        if (!response.ok) {

          const errorData =
            await response.json();


          throw new Error(

            errorData.detail

            ||

            "Failed to generate study plan"

          );

        }


        const data =
          await response.json();


        setStudyPlan(data);


        await loadStudyTasks();


        setMessage(
          "Personalized study plan generated successfully!"
        );

      }

      catch (error) {

        console.error(error);

        setError(
          error.message
        );

      }

      finally {

        setLoading(false);

      }

    };


  /* UPDATE TASK */

  const toggleTaskCompletion =
    async (

      taskId,
      currentStatus

    ) => {

      try {

        const response =
          await fetch(

            `${API_URL}/api/study-tasks/${taskId}`,

            {

              method: "PUT",

              headers: {

                "Content-Type":
                  "application/json"

              },

              body:

                JSON.stringify({

                  completed:
                    !currentStatus

                })

            }

          );


        if (!response.ok) {

          throw new Error(
            "Failed to update task"
          );

        }


        await loadStudyTasks();


        setMessage(

          currentStatus

            ?

            "Task marked as pending."

            :

            "Task completed successfully!"

        );

      }

      catch (error) {

        console.error(error);

        setError(
          error.message
        );

      }

    };


  return (

    <div className="page">

      <h1>
        📚 Personalized Study Plan
      </h1>


      <p>

        Your AI-generated study plan is based
        on your assessment performance.

      </p>


      {!assessmentData && (

        <div className="empty-card">

          <h2>
            📝 Assessment Required
          </h2>


          <p>

            Please complete your assessment first.

          </p>

        </div>

      )}


      {assessmentData && (

        <div className="assessment-preview">

          <h2>
            Your Latest Assessment
          </h2>


          <p>

            Overall Score:

            <strong>

              {" "}

              {
                assessmentData.overall_score
              }%

            </strong>

          </p>


          <h3>
            ⚠️ Areas to Improve
          </h3>


          <div className="tags">

            {

              assessmentData
                .weak_areas
                .length > 0

                ?

                assessmentData
                  .weak_areas
                  .map(

                    (
                      area,
                      index
                    ) => (

                      <span
                        key={index}
                      >

                        {area}

                      </span>

                    )

                  )

                :

                <p>

                  No major weak areas.

                </p>

            }

          </div>


          <button

            className="action-button"

            onClick={
              generateStudyPlan
            }

            disabled={
              loading
            }

          >

            {

              loading

                ?

                "Generating..."

                :

                "🤖 Generate AI Study Plan"

            }

          </button>

        </div>

      )}


      {message && (

        <p
          className="success-message"
        >

          ✅ {message}

        </p>

      )}


      {error && (

        <p
          className="error-message"
        >

          ❌ {error}

        </p>

      )}


      {studyPlan && (

        <div
          className="study-plan-result"
        >

          <h2>

            🤖 Your Personalized Study Plan

          </h2>


          <p>

            Overall Score:

            {" "}

            <strong>

              {
                studyPlan.overall_score
              }%

            </strong>

          </p>


          <div
            className="result-section"
          >

            <h3>

              💪 Strong Areas

            </h3>


            <div
              className="tags"
            >

              {

                studyPlan
                  .strong_areas
                  .map(

                    (
                      area,
                      index
                    ) => (

                      <span
                        key={index}
                      >

                        {area}

                      </span>

                    )

                  )

              }

            </div>

          </div>


          <div
            className="result-section"
          >

            <h3>

              ⚠️ Focus Areas

            </h3>


            <div
              className="tags"
            >

              {

                studyPlan
                  .weak_areas
                  .map(

                    (
                      area,
                      index
                    ) => (

                      <span
                        key={index}
                      >

                        {area}

                      </span>

                    )

                  )

              }

            </div>

          </div>

        </div>

      )}


      {/* STUDY TASKS */}

      <div
        className="ai-study-plan"
      >

        <h2>
          📅 Your Study Tasks
        </h2>


        {

          tasks.length === 0

            ?

            <p>

              No study tasks available.
              Generate your AI study plan first.

            </p>

            :

            tasks.map(

              (task) => (

                <div

                  className={`plan-item ${
                    task.completed
                      ? "completed-task"
                      : ""
                  }`}

                  key={task.id}

                >

                  <div
                    className="task-header"
                  >

                    <h3>

                      📅 {task.day}

                    </h3>


                    <span>

                      {

                        task.completed

                          ?

                          "✅ Completed"

                          :

                          "⏳ Pending"

                      }

                    </span>

                  </div>


                  <h3>

                    📚 {task.subject}

                  </h3>


                  <p>

                    <strong>
                      Task:
                    </strong>

                    {" "}

                    {task.task}

                  </p>


                  <p>

                    <strong>
                      Difficulty:
                    </strong>

                    {" "}

                    🎯 {task.difficulty}

                  </p>


                  <p>

                    <strong>
                      Duration:
                    </strong>

                    {" "}

                    ⏱️ {task.hours}
                    {" "}
                    hour(s)

                  </p>


                  <button

                    className={

                      task.completed

                        ?

                        "task-complete-button completed"

                        :

                        "task-complete-button"

                    }

                    onClick={() =>

                      toggleTaskCompletion(

                        task.id,

                        task.completed

                      )

                    }

                  >

                    {

                      task.completed

                        ?

                        "↩ Mark as Pending"

                        :

                        "✅ Mark as Completed"

                    }

                  </button>

                </div>

              )

            )

        }

      </div>

    </div>

  );

}


/* =========================
   PROGRESS
========================= */

function Progress() {

  const [progressResult,
    setProgressResult] =
    useState(null);

  const [loading,
    setLoading] =
    useState(true);

  const [error,
    setError] =
    useState("");


  useEffect(() => {

    loadProgress();

  }, []);


  const loadProgress =
    async () => {

      try {

        setLoading(true);

        setError("");


        const response =
          await fetch(

            `${API_URL}/api/study-tasks/${getStudentId()}`

          );


        if (!response.ok) {

          throw new Error(
            "Failed to load study tasks"
          );

        }


        const data =
          await response.json();


        const tasks =
          data.tasks || [];


        const completedTasks =

          tasks.filter(
            (task) =>
              task.completed
          ).length;


        const totalTasks =
          tasks.length;


        const progressPercentage =

          totalTasks > 0

            ?

            Math.round(

              (
                completedTasks /
                totalTasks
              )

              *

              100

            )

            :

            0;


        let status =
          "Not Started";


        if (
          progressPercentage === 100
        ) {

          status =
            "Completed";

        }

        else if (
          progressPercentage >= 75
        ) {

          status =
            "Excellent Progress";

        }

        else if (
          progressPercentage >= 50
        ) {

          status =
            "Good Progress";

        }

        else if (
          progressPercentage > 0
        ) {

          status =
            "In Progress";

        }


        setProgressResult({

          completed_tasks:
            completedTasks,

          total_tasks:
            totalTasks,

          progress_percentage:
            progressPercentage,

          status:
            status

        });

      }

      catch (error) {

        console.error(error);

        setError(
          error.message
        );

      }

      finally {

        setLoading(false);

      }

    };


  return (

    <div className="page">

      <h1>
        📈 Progress Tracking
      </h1>


      <p>

        Your progress is automatically
        calculated from completed
        study plan tasks.

      </p>


      <button

        className="action-button"

        onClick={loadProgress}

        disabled={loading}

      >

        {

          loading

            ?

            "Loading..."

            :

            "🔄 Refresh Progress"

        }

      </button>


      {error && (

        <p
          className="error-message"
        >

          ❌ {error}

        </p>

      )}


      {loading && (

        <p>

          Loading your progress...

        </p>

      )}


      {progressResult && !loading && (

        <div
          className="progress-result-card"
        >

          <h2>
            🎯 Your Progress Result
          </h2>


          <div
            className="progress-circle-container"
          >

            <div
              className="progress-percentage"
            >

              {
                progressResult
                  .progress_percentage
              }%

            </div>


            <p>
              Overall Progress
            </p>

          </div>


          <div
            className="large-progress-bar"
          >

            <div

              className="large-progress-fill"

              style={{

                width:

                  `${progressResult.progress_percentage}%`

              }}

            />

          </div>


          <div
            className="progress-details"
          >

            <div>

              <h3>
                Completed
              </h3>

              <p>

                {
                  progressResult
                    .completed_tasks
                }

              </p>

            </div>


            <div>

              <h3>
                Total Tasks
              </h3>

              <p>

                {
                  progressResult
                    .total_tasks
                }

              </p>

            </div>


            <div>

              <h3>
                Status
              </h3>

              <p>

                {
                  progressResult
                    .status
                }

              </p>

            </div>

          </div>

        </div>

      )}

    </div>

  );

}


/* =========================
   PRACTICE
========================= */

function Practice() {

  const [selectedTopic, setSelectedTopic] =
    useState("DSA");

  const [difficulty, setDifficulty] =
    useState("Easy");

  const [questionData, setQuestionData] =
    useState(null);

  const [selectedAnswer, setSelectedAnswer] =
    useState("");

  const [result, setResult] =
    useState(null);

  const [loading, setLoading] =
    useState(false);

  const [error, setError] =
    useState("");


  // ---------------------------------
  // LOAD ADAPTIVE QUESTION
  // ---------------------------------

  const loadQuestion = async (
    topic = selectedTopic,
    level = difficulty
  ) => {

    try {

      setLoading(true);

      setError("");

      setResult(null);

      setSelectedAnswer("");


      const response = await fetch(

        `${API_URL}/api/practice/adaptive?topic=${encodeURIComponent(
          topic
        )}&difficulty=${encodeURIComponent(
          level
        )}`

      );


      const data =
        await response.json();


      if (!response.ok) {

        throw new Error(

          data.detail ||
          "Failed to load question"

        );

      }


      setQuestionData(data);


      // Update difficulty based on
      // actual question returned

      setDifficulty(
        data.difficulty
      );


    }

    catch (error) {

      console.error(error);

      setError(
        error.message
      );

    }

    finally {

      setLoading(false);

    }

  };


  // ---------------------------------
  // START PRACTICE
  // ---------------------------------

  const startPractice = () => {

    setDifficulty("Easy");

    loadQuestion(
      selectedTopic,
      "Easy"
    );

  };


  // ---------------------------------
  // SELECT ANSWER
  // ---------------------------------

  const selectAnswer = (answer) => {

    if (result) {

      return;

    }


    setSelectedAnswer(
      answer
    );

  };


  // ---------------------------------
  // SUBMIT ANSWER
  // ---------------------------------

  const submitAnswer = async () => {

    if (!selectedAnswer) {

      alert(
        "Please select an answer."
      );

      return;

    }


    if (!questionData) {

      return;

    }


    try {

      setLoading(true);

      setError("");


      const response = await fetch(

        `${API_URL}/api/practice/adaptive/answer?topic=${encodeURIComponent(
          selectedTopic
        )}&difficulty=${encodeURIComponent(
          difficulty
        )}&answer=${encodeURIComponent(
          selectedAnswer
        )}`,

        {

          method: "POST"

        }

      );


      const data =
        await response.json();


      if (!response.ok) {

        throw new Error(

          data.detail ||
          "Failed to check answer"

        );

      }


      setResult(data);


    }

    catch (error) {

      console.error(error);

      setError(
        error.message
      );

    }

    finally {

      setLoading(false);

    }

  };


  // ---------------------------------
  // NEXT QUESTION
  // ---------------------------------

  const nextQuestion = () => {

    if (!result) {

      return;

    }


    const nextDifficulty =
      result.next_difficulty;


    setDifficulty(
      nextDifficulty
    );


    loadQuestion(

      selectedTopic,

      nextDifficulty

    );

  };


  return (

    <div className="page">

      <h1>
        💻 Adaptive Practice
      </h1>


      <p>
        Practice questions that automatically
        adjust based on your performance.
      </p>


      {/* ---------------------------------
          TOPIC SELECTION
      ---------------------------------- */}

      <div className="practice-card">

        <h2>
          🤖 Adaptive Practice Agent
        </h2>


        <p>
          Select a topic and start practicing.
          The difficulty will automatically change
          based on your answers.
        </p>


        <div className="input-group">

          <label>
            Select Topic
          </label>


          <select

            value={selectedTopic}

            onChange={(event) => {

              setSelectedTopic(
                event.target.value
              );

              setQuestionData(null);

              setResult(null);

              setSelectedAnswer("");

              setDifficulty("Easy");

            }}

          >

            <option value="DSA">
              DSA
            </option>


            <option value="DBMS">
              DBMS
            </option>


            <option value="OOP">
              OOP
            </option>


            <option value="Operating Systems">
              Operating Systems
            </option>


            <option value="Aptitude">
              Aptitude
            </option>

          </select>

        </div>


        <button

          className="action-button"

          onClick={startPractice}

          disabled={loading}

        >

          {loading

            ? "Loading..."

            : "🚀 Start Practice"

          }

        </button>

      </div>


      {/* ERROR */}

      {error && (

        <p className="error-message">

          ❌ {error}

        </p>

      )}


      {/* ---------------------------------
          QUESTION
      ---------------------------------- */}

      {questionData && (

        <div className="question-card">

          <div className="question-info">

            <span>

              📚 {questionData.topic}

            </span>


            <span>

              🎯 Difficulty:

              {" "}

              {questionData.difficulty}

            </span>

          </div>


          <h2>

            {questionData.question}

          </h2>


          <div className="options">

            {questionData.options.map(

              (
                option,
                index
              ) => {

                const isSelected =
                  selectedAnswer === option;


                const isCorrect =

                  result &&
                  option ===
                  result.correct_answer;


                const isWrong =

                  result &&
                  isSelected &&
                  option !==
                  result.correct_answer;


                let optionClass =
                  "option-button";


                if (

                  isSelected &&
                  !result

                ) {

                  optionClass +=
                    " selected-option";

                }


                if (isCorrect) {

                  optionClass +=
                    " correct-option";

                }


                if (isWrong) {

                  optionClass +=
                    " incorrect-option";

                }


                return (

                  <button

                    key={index}

                    className={
                      optionClass
                    }

                    onClick={() =>

                      selectAnswer(
                        option
                      )

                    }

                    disabled={

                      result !== null

                    }

                  >

                    {option}

                  </button>

                );

              }

            )}

          </div>


          {/* SUBMIT ANSWER */}

          {!result && (

            <button

              className="submit-button"

              onClick={
                submitAnswer
              }

              disabled={
                loading
              }

            >

              {loading

                ? "Checking..."

                : "Submit Answer"

              }

            </button>

          )}


          {/* ---------------------------------
              RESULT
          ---------------------------------- */}

          {result && (

            <div className="result-card">

              <h2>

                {result.is_correct

                  ? "🎉 Correct Answer!"

                  : "❌ Incorrect Answer"

                }

              </h2>


              <p>

                <strong>

                  Correct Answer:

                </strong>

                {" "}

                {
                  result.correct_answer
                }

              </p>


              <p>

                <strong>

                  Next Difficulty:

                </strong>

                {" "}

                🎯

                {" "}

                {
                  result.next_difficulty
                }

              </p>


              <p>

                🤖

                {" "}

                {
                  result.agent_message
                }

              </p>


              <button

                className="action-button"

                onClick={
                  nextQuestion
                }

              >

                ➡️ Next Question

              </button>

            </div>

          )}

        </div>

      )}

    </div>

  );

}


/* =========================
   PLACEMENT TEST
========================= */

function PlacementTest() {

  const [questions, setQuestions] =
    useState([]);

  const [answers, setAnswers] =
    useState({});

  const [loading, setLoading] =
    useState(false);

  const [started, setStarted] =
    useState(false);

  const [submitted, setSubmitted] =
    useState(false);

  const [result, setResult] =
    useState(null);

  const [error, setError] =
    useState("");


  // =========================
  // START TEST
  // =========================

  const startTest = async () => {

    try {

      setLoading(true);

      setError("");

      setResult(null);

      setSubmitted(false);

      setAnswers({});


      const response =
        await fetch(
          `${API_URL}/api/test`
        );


      const data =
        await response.json();


      if (!response.ok) {

        throw new Error(
          data.detail ||
          "Failed to load placement test"
        );

      }


      setQuestions(
        data.questions || []
      );


      setStarted(true);

    }

    catch (error) {

      console.error(error);

      setError(
        error.message
      );

    }

    finally {

      setLoading(false);

    }

  };


  // =========================
  // SELECT ANSWER
  // =========================

  const selectAnswer = (
    questionIndex,
    answer
  ) => {

    if (submitted) {

      return;

    }


    setAnswers({

      ...answers,

      [questionIndex]:
        answer

    });

  };


  // =========================
  // SUBMIT TEST
  // =========================

  const submitTest = async () => {

    if (
      questions.length === 0
    ) {

      return;

    }


    const unansweredCount =

      questions.length -

      Object.keys(
        answers
      ).length;


    if (
      unansweredCount > 0
    ) {

      const confirmSubmit =
        window.confirm(

          `You still have ${unansweredCount} unanswered question(s). Submit anyway?`

        );


      if (!confirmSubmit) {

        return;

      }

    }


    try {

      setLoading(true);

      setError("");


      const answerArray =
        questions.map(

          (
            question,
            index
          ) =>

            answers[index] || ""

        );


      const response =
        await fetch(

          `${API_URL}/api/test/submit`,

          {

            method: "POST",

            headers: {

              "Content-Type":
                "application/json"

            },

            body:

              JSON.stringify({

                student_id:
                  getStudentId(),

                answers:
                  answerArray

              })

          }

        );


      const data =
        await response.json();


      if (!response.ok) {

        throw new Error(

          data.detail ||

          "Failed to submit test"

        );

      }


      setResult(data);

      setSubmitted(true);

    }

    catch (error) {

      console.error(error);

      setError(
        error.message
      );

    }

    finally {

      setLoading(false);

    }

  };


  // =========================
  // RETAKE TEST
  // =========================

  const retakeTest = () => {

    setQuestions([]);

    setAnswers({});

    setResult(null);

    setSubmitted(false);

    setStarted(false);

    setError("");

  };


  // =========================
  // UI
  // =========================

  return (

    <div className="page">

      <h1>
        🧪 Placement Test
      </h1>


      <p>
        Test your knowledge across
        DSA, DBMS, OOP, Operating Systems
        and Aptitude.
      </p>


      {/* ERROR */}

      {error && (

        <p className="error-message">

          ❌ {error}

        </p>

      )}


      {/* START TEST */}

      {!started && (

        <div className="practice-card">

          <h2>
            🎯 Ready for the Placement Test?
          </h2>


          <p>

            The test contains questions from
            multiple placement preparation topics.

          </p>


          <button

            className="action-button"

            onClick={startTest}

            disabled={loading}

          >

            {

              loading

                ?

                "Loading Test..."

                :

                "🚀 Start Placement Test"

            }

          </button>

        </div>

      )}


      {/* QUESTIONS */}

      {started &&

        questions.length > 0 &&

        !submitted && (

          <>

            <div className="test-info">

              <h3>

                Total Questions:

                {" "}

                {questions.length}

              </h3>


              <p>

                Answer all questions and
                submit the test.

              </p>

            </div>


            {

              questions.map(

                (
                  question,
                  questionIndex
                ) => (

                  <div

                    className="question-card"

                    key={
                      questionIndex
                    }

                  >

                    <div className="question-info">

                      <span>

                        Question

                        {" "}

                        {questionIndex + 1}

                      </span>


                      <span>

                        📚

                        {" "}

                        {question.topic}

                      </span>


                      <span>

                        🎯

                        {" "}

                        {question.difficulty}

                      </span>

                    </div>


                    <h2>

                      {question.question}

                    </h2>


                    <div className="options">

                      {

                        question.options.map(

                          (
                            option,
                            optionIndex
                          ) => (

                            <button

                              key={
                                optionIndex
                              }

                              className={

                                `option-button ${

                                  answers[
                                    questionIndex
                                  ] === option

                                    ?

                                    "selected-option"

                                    :

                                    ""

                                }`

                              }

                              onClick={() =>

                                selectAnswer(

                                  questionIndex,

                                  option

                                )

                              }

                            >

                              {option}

                            </button>

                          )

                        )

                      }

                    </div>

                  </div>

                )

              )

            }


            <button

              className="submit-button"

              onClick={submitTest}

              disabled={loading}

            >

              {

                loading

                  ?

                  "Submitting Test..."

                  :

                  "Submit Placement Test"

              }

            </button>

          </>

        )}


      {/* RESULT */}

      {submitted && result && (

        <div className="result-card">

          <h2>
            🎉 Placement Test Completed!
          </h2>


          <p>

            <strong>

              Score:

            </strong>

            {" "}

            {result.score}

            {" "}

            /

            {" "}

            {result.total_questions}

          </p>


          <p>

            <strong>

              Percentage:

            </strong>

            {" "}

            {result.percentage}%

          </p>


          <div className="progress-bar">

            <div

              className="progress-fill"

              style={{

                width:

                  `${result.percentage}%`

              }}

            />

          </div>


          <br />


          <button

            className="action-button"

            onClick={retakeTest}

          >

            🔄 Retake Test

          </button>

        </div>

      )}

    </div>

  );

}


export default App;