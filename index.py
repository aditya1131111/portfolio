import { useState, useEffect, useRef } from "react";
import {
  Github, Linkedin, Mail, ExternalLink, ChevronDown,
  Cpu, Database, BrainCircuit, Code2, Server, ArrowUpRight,
  Terminal, Sparkles, BookOpen, Briefcase, Zap
} from "lucide-react";
import {
  Radar, RadarChart, PolarGrid, PolarAngleAxis,
  PolarRadiusAxis, ResponsiveContainer, Tooltip
} from "recharts";

/* ═══════════════════════════════════════════════════════════════
   THEME  —  Deep Purple / Cosmic Neural
   Primary:   #a855f7  purple-500
   Secondary: #ec4899  pink-500
   Accent:    #06b6d4  cyan-400
   Base bg:   #0a0a12
   Surface:   #12111f
   Border:    #2a2540
═══════════════════════════════════════════════════════════════ */

/* ─── DATA ─────────────────────────────────────────────────── */
const SKILLS = [
  { subject: "Data Engineering", A: 88, fullMark: 100 },
  { subject: "Model Architecture", A: 82, fullMark: 100 },
  { subject: "Math Theory", A: 75, fullMark: 100 },
  { subject: "Frontend Dev", A: 70, fullMark: 100 },
  { subject: "Backend Dev", A: 78, fullMark: 100 },
];

const PROJECTS = [
  {
    title: "NeuralFlow Pipeline",
    desc: "An end-to-end MLOps pipeline that automates model training, versioning, and deployment to production. Reduced model release cycles from days to under 30 minutes.",
    tags: ["Python", "Airflow", "Docker", "MLflow"],
    link: "#",
    accent: "#a855f7",
  },
  {
    title: "Semantic Search Engine",
    desc: "Built a vector-based semantic search system over 10M+ documents using FAISS and sentence transformers. Improved retrieval accuracy by 40% over BM25 baseline.",
    tags: ["PyTorch", "FAISS", "FastAPI", "Redis"],
    link: "#",
    accent: "#ec4899",
  },
  {
    title: "Real-Time Fraud Detector",
    desc: "Streaming anomaly detection system processing 50k transactions/sec using graph neural networks. Achieved 99.3% precision with sub-5ms latency.",
    tags: ["Kafka", "PySpark", "GNN", "SQL"],
    link: "#",
    accent: "#06b6d4",
  },
  {
    title: "LLM Fine-Tuning Framework",
    desc: "Parameter-efficient fine-tuning toolkit supporting LoRA, QLoRA, and prefix tuning across major open-source LLMs. Reduces GPU memory requirements by 60%.",
    tags: ["Transformers", "LoRA", "CUDA", "Python"],
    link: "#",
    accent: "#818cf8",
  },
  {
    title: "DataViz Dashboard",
    desc: "Interactive analytics platform for exploring high-dimensional ML experiment results. Features custom dimensionality reduction visualizations and live metric streaming.",
    tags: ["React", "D3.js", "WebSockets", "Postgres"],
    link: "#",
    accent: "#f472b6",
  },
  {
    title: "AutoML Benchmarker",
    desc: "Automated benchmarking suite that evaluates 20+ AutoML frameworks across diverse dataset profiles. Generates actionable selection reports for data scientists.",
    tags: ["scikit-learn", "Optuna", "Pandas", "LaTeX"],
    link: "#",
    accent: "#34d399",
  },
];

const TIMELINE = [
  {
    type: "education",
    icon: BookOpen,
    period: "2022 – Present",
    title: "M.S. Computer Science — AI/ML Specialization",
    org: "Institute of Technology",
    detail: "Thesis: Efficient Transformers for Low-Resource NLP. GPA 3.94/4.0.",
  },
  {
    type: "experience",
    icon: Briefcase,
    period: "Summer 2024",
    title: "ML Engineering Intern",
    org: "Stealth AI Startup",
    detail: "Shipped a real-time recommendation engine serving 2M daily active users. Reduced inference latency by 35%.",
  },
  {
    type: "experience",
    icon: Briefcase,
    period: "Summer 2023",
    title: "Data Science Intern",
    org: "FinTech Corp",
    detail: "Built credit-risk models using XGBoost and SHAP explainability. Deployed via REST API on AWS SageMaker.",
  },
  {
    type: "education",
    icon: BookOpen,
    period: "2018 – 2022",
    title: "B.Tech Computer Science",
    org: "National Institute of Engineering",
    detail: "Minor in Statistics. Ranked in top 5% of graduating class.",
  },
];

/* ─── ANIMATED COUNTER ──────────────────────────────────────── */
const useCount = (target, duration = 1500) => {
  const [val, setVal] = useState(0);
  useEffect(() => {
    let start = null;
    const step = (ts) => {
      if (!start) start = ts;
      const p = Math.min((ts - start) / duration, 1);
      setVal(Math.floor(p * target));
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }, [target, duration]);
  return val;
};

/* ─── TYPEWRITER ────────────────────────────────────────────── */
const TypewriterText = ({ words }) => {
  const [current, setCurrent] = useState(0);
  const [displayed, setDisplayed] = useState("");
  const [deleting, setDeleting] = useState(false);
  useEffect(() => {
    const word = words[current];
    let t;
    if (!deleting && displayed.length < word.length) {
      t = setTimeout(() => setDisplayed(word.slice(0, displayed.length + 1)), 80);
    } else if (!deleting && displayed.length === word.length) {
      t = setTimeout(() => setDeleting(true), 2000);
    } else if (deleting && displayed.length > 0) {
      t = setTimeout(() => setDisplayed(displayed.slice(0, -1)), 45);
    } else {
      setDeleting(false);
      setCurrent((c) => (c + 1) % words.length);
    }
    return () => clearTimeout(t);
  }, [displayed, deleting, current, words]);
  return (
    <span>
      {displayed}
      <span
        className="inline-block w-[3px] h-[1em] ml-1 align-middle animate-pulse"
        style={{ background: "#a855f7", borderRadius: 1 }}
      />
    </span>
  );
};

/* ─── AURORA / MESH BACKGROUND ──────────────────────────────── */
const AuroraBg = () => (
  <div className="pointer-events-none absolute inset-0 overflow-hidden">
    <div
      className="absolute rounded-full blur-[160px]"
      style={{
        width: 700, height: 700,
        top: "5%", left: "50%",
        transform: "translateX(-50%)",
        background: "radial-gradient(circle, #7c3aed 0%, #a855f7 40%, transparent 70%)",
        opacity: 0.28,
        animation: "aurorapulse 8s ease-in-out infinite",
      }}
    />
    <div
      className="absolute rounded-full blur-[120px]"
      style={{
        width: 420, height: 420,
        top: "20%", right: "-5%",
        background: "radial-gradient(circle, #ec4899 0%, #f472b6 50%, transparent 70%)",
        opacity: 0.18,
        animation: "aurorapulse 6s ease-in-out infinite 2s",
      }}
    />
    <div
      className="absolute rounded-full blur-[100px]"
      style={{
        width: 320, height: 320,
        bottom: "10%", left: "-3%",
        background: "radial-gradient(circle, #06b6d4 0%, #0e7490 50%, transparent 70%)",
        opacity: 0.14,
        animation: "aurorapulse 7s ease-in-out infinite 1s",
      }}
    />
    <div
      className="absolute inset-0"
      style={{
        backgroundImage: "radial-gradient(circle, #a855f7 1px, transparent 1px)",
        backgroundSize: "32px 32px",
        opacity: 0.055,
      }}
    />
    <style>{`
      @keyframes aurorapulse {
        0%,100%{opacity:.18;transform:scale(1) translateX(-50%);}
        50%{opacity:.30;transform:scale(1.08) translateX(-50%);}
      }
      @keyframes floatorb {
        0%,100%{transform:translateY(0) scale(1);opacity:.55;}
        50%{transform:translateY(-18px) scale(1.15);opacity:.85;}
      }
      @keyframes slideinleft {
        from{opacity:0;transform:translateX(-60px);}
        to{opacity:1;transform:translateX(0);}
      }
      @keyframes slideinright {
        from{opacity:0;transform:translateX(60px);}
        to{opacity:1;transform:translateX(0);}
      }
      @keyframes slideinup {
        from{opacity:0;transform:translateY(40px);}
        to{opacity:1;transform:translateY(0);}
      }
      .al{animation:slideinleft .85s cubic-bezier(.16,1,.3,1) both;}
      .ar{animation:slideinright .85s cubic-bezier(.16,1,.3,1) .15s both;}
      .au1{animation:slideinup .7s cubic-bezier(.16,1,.3,1) .1s both;}
      .au2{animation:slideinup .7s cubic-bezier(.16,1,.3,1) .25s both;}
      .au3{animation:slideinup .7s cubic-bezier(.16,1,.3,1) .4s both;}
      .au4{animation:slideinup .7s cubic-bezier(.16,1,.3,1) .55s both;}
    `}</style>
  </div>
);

/* ─── FLOATING ORBS ─────────────────────────────────────────── */
const FloatingOrbs = () => {
  const orbs = [
    { s: 24, x: "15%", y: "25%", c: "#a855f7", d: 0 },
    { s: 16, x: "80%", y: "15%", c: "#ec4899", d: 1.5 },
    { s: 32, x: "70%", y: "70%", c: "#06b6d4", d: 0.8 },
    { s: 12, x: "25%", y: "75%", c: "#818cf8", d: 2.2 },
    { s: 20, x: "55%", y: "40%", c: "#f472b6", d: 1 },
    { s: 14, x: "90%", y: "50%", c: "#a78bfa", d: 3 },
    { s: 10, x: "10%", y: "55%", c: "#67e8f9", d: 2 },
  ];
  return (
    <div className="pointer-events-none absolute inset-0 overflow-hidden">
      {orbs.map((o, i) => (
        <div
          key={i}
          className="absolute rounded-full"
          style={{
            width: o.s, height: o.s,
            left: o.x, top: o.y,
            background: o.c,
            boxShadow: `0 0 ${o.s * 2}px ${o.c}`,
            animation: `floatorb ${5 + o.d}s ease-in-out infinite ${o.d}s`,
          }}
        />
      ))}
    </div>
  );
};

/* ─── CUSTOM RADAR TOOLTIP ──────────────────────────────────── */
const CustomTooltip = ({ active, payload }) => {
  if (active && payload?.length) {
    return (
      <div style={{ background: "#1a1830", border: "1px solid #a855f740", borderRadius: 10, padding: "8px 14px", boxShadow: "0 8px 32px #a855f720" }}>
        <div className="font-bold text-white text-sm">{payload[0].payload.subject}</div>
        <div style={{ color: "#a855f7" }} className="text-sm">{payload[0].value}%</div>
      </div>
    );
  }
  return null;
};

/* ─── STAT ──────────────────────────────────────────────────── */
const Stat = ({ value, label }) => {
  const n = useCount(value);
  return (
    <div className="text-center">
      <div className="text-3xl font-black font-mono" style={{ color: "#a855f7" }}>{n}+</div>
      <div className="text-[10px] uppercase tracking-widest mt-0.5" style={{ color: "#4b4870" }}>{label}</div>
    </div>
  );
};

/* ─── TAG ───────────────────────────────────────────────────── */
const Tag = ({ label }) => (
  <span
    className="inline-flex items-center px-2.5 py-0.5 rounded-full text-[11px] font-mono font-medium"
    style={{ background: "#1e1b33", color: "#c4b5fd", border: "1px solid #3b2f6a" }}
  >
    {label}
  </span>
);

/* ─── PROJECT CARD ──────────────────────────────────────────── */
const ProjectCard = ({ project, idx }) => {
  const [hov, setHov] = useState(false);
  return (
    <div
      className="relative rounded-xl overflow-hidden transition-all duration-300"
      style={{
        background: "#12111f",
        border: `1px solid ${hov ? project.accent + "55" : "#2a2540"}`,
        boxShadow: hov ? `0 20px 60px ${project.accent}20` : "none",
        transform: hov ? "translateY(-4px)" : "none",
        animationDelay: `${idx * 80}ms`,
      }}
      onMouseEnter={() => setHov(true)}
      onMouseLeave={() => setHov(false)}
    >
      <div
        className="h-[2px] w-full transition-all duration-500"
        style={{ background: hov ? `linear-gradient(90deg,${project.accent},transparent)` : "transparent" }}
      />
      <div className="p-6">
        <div className="flex items-start justify-between mb-3">
          <h3
            className="text-base font-bold leading-tight transition-colors duration-200"
            style={{ color: hov ? project.accent : "#f1f0ff" }}
          >
            {project.title}
          </h3>
          <a
            href={project.link}
            className="ml-3 flex-shrink-0 transition-colors duration-200"
            style={{ color: hov ? project.accent : "#3b3a58" }}
            target="_blank" rel="noreferrer"
          >
            <ArrowUpRight size={17} />
          </a>
        </div>
        <p className="text-sm leading-relaxed mb-4" style={{ color: "#7b7a9e" }}>{project.desc}</p>
        <div className="flex flex-wrap gap-1.5">
          {project.tags.map((t) => <Tag key={t} label={t} />)}
        </div>
      </div>
    </div>
  );
};

/* ─── TIMELINE ITEM ─────────────────────────────────────────── */
const TimelineItem = ({ item, last }) => {
  const Icon = item.icon;
  const edu = item.type === "education";
  return (
    <div className="relative flex gap-6 group">
      {!last && (
        <div
          className="absolute left-[19px] top-10 bottom-0 w-px"
          style={{ background: "linear-gradient(to bottom,#3b2f6a,transparent)" }}
        />
      )}
      <div
        className="flex-shrink-0 w-10 h-10 rounded-full flex items-center justify-center border transition-all duration-300 group-hover:scale-110"
        style={
          edu
            ? { background: "#1e1b33", border: "1px solid #7c3aed60", color: "#a855f7" }
            : { background: "#0e1e1c", border: "1px solid #06b6d460", color: "#06b6d4" }
        }
      >
        <Icon size={16} />
      </div>
      <div className="pb-10">
        <span
          className="inline-block text-xs font-mono mb-1 rounded px-2 py-0.5"
          style={{ color: "#5b5a7e", border: "1px solid #2a2540" }}
        >
          {item.period}
        </span>
        <h4 className="text-sm font-bold mt-1" style={{ color: "#f1f0ff" }}>{item.title}</h4>
        <p className="text-xs font-semibold mb-2" style={{ color: "#a855f7" }}>{item.org}</p>
        <p className="text-sm leading-relaxed" style={{ color: "#7b7a9e" }}>{item.detail}</p>
      </div>
    </div>
  );
};

/* ─── SECTION HEADER ────────────────────────────────────────── */
const SectionHeader = ({ num, label, title, accent, sub }) => (
  <div className="mb-16">
    <div className="flex items-center gap-3 mb-3">
      <div className="h-px w-12" style={{ background: `${accent}70` }} />
      <span className="text-xs font-mono uppercase tracking-widest" style={{ color: accent }}>
        {num} · {label}
      </span>
    </div>
    <h2 className="text-3xl md:text-5xl font-black" style={{ color: "#f1f0ff" }}>{title}</h2>
    {sub && <p className="mt-3 max-w-lg text-sm leading-relaxed" style={{ color: "#7b7a9e" }}>{sub}</p>}
  </div>
);

/* ─── NAV ───────────────────────────────────────────────────── */
const NAV_LINKS = ["Skills", "Projects", "Timeline", "Contact"];
const Nav = () => {
  const [scrolled, setScrolled] = useState(false);
  useEffect(() => {
    const h = () => setScrolled(window.scrollY > 40);
    window.addEventListener("scroll", h);
    return () => window.removeEventListener("scroll", h);
  }, []);

  return (
    <nav
      className="fixed top-0 left-0 right-0 z-50 transition-all duration-300"
      style={{
        padding: scrolled ? "12px 0" : "20px 0",
        background: scrolled ? "rgba(10,10,18,0.88)" : "transparent",
        backdropFilter: scrolled ? "blur(18px)" : "none",
        borderBottom: scrolled ? "1px solid #2a2540" : "none",
      }}
    >
      <div className="max-w-6xl mx-auto px-6 flex items-center justify-between">
        <div className="flex items-center gap-2 font-mono text-sm font-bold" style={{ color: "#a855f7" }}>
          <div
            className="w-7 h-7 rounded-lg flex items-center justify-center"
            style={{ background: "#1e1b33", border: "1px solid #7c3aed50" }}
          >
            <Terminal size={13} />
          </div>
          alex.dev
        </div>

        <div className="hidden md:flex items-center gap-8">
          {NAV_LINKS.map((l) => (
            <a
              key={l}
              href={`#${l.toLowerCase()}`}
              className="text-xs uppercase tracking-widest font-medium transition-colors duration-200"
              style={{ color: "#5b5a7e" }}
              onMouseEnter={(e) => (e.target.style.color = "#a855f7")}
              onMouseLeave={(e) => (e.target.style.color = "#5b5a7e")}
            >
              {l}
            </a>
          ))}
        </div>

        <a
          href="#contact"
          className="hidden md:flex items-center gap-2 text-xs font-mono font-bold px-4 py-2 rounded-lg transition-all duration-200"
          style={{ background: "#1e1b33", border: "1px solid #7c3aed50", color: "#a855f7" }}
          onMouseEnter={(e) => { e.currentTarget.style.background = "#2d1f5e"; e.currentTarget.style.borderColor = "#a855f7"; }}
          onMouseLeave={(e) => { e.currentTarget.style.background = "#1e1b33"; e.currentTarget.style.borderColor = "#7c3aed50"; }}
        >
          <Zap size={13} /> Hire Me
        </a>
      </div>
    </nav>
  );
};

/* ═══════════════════════════════════════════════════════════════
   APP
═══════════════════════════════════════════════════════════════ */
export default function App() {
  return (
    <div
      className="min-h-screen text-white"
      style={{ background: "#0a0a12", fontFamily: "'Sora','Plus Jakarta Sans',system-ui,sans-serif" }}
    >
      <Nav />

      {/* ══ HERO ════════════════════════════════════════════════ */}
      <section className="relative min-h-screen flex items-center overflow-hidden" style={{ paddingTop: 80 }}>
        <AuroraBg />
        <FloatingOrbs />

        {/* horizontal shimmer line */}
        <div
          className="pointer-events-none absolute left-0 right-0"
          style={{
            top: "50%", height: 1,
            background: "linear-gradient(90deg,transparent,#a855f718,#ec489918,transparent)",
          }}
        />

        <div className="relative z-10 max-w-6xl mx-auto px-6 w-full">
          <div className="grid md:grid-cols-2 gap-12 items-center" style={{ minHeight: "80vh" }}>

            {/* LEFT */}
            <div className="al">
              {/* Status badge */}
              <div
                className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full text-xs font-mono mb-8"
                style={{ background: "#1e1b33", border: "1px solid #a855f730", color: "#c084fc" }}
              >
                <span className="w-1.5 h-1.5 rounded-full animate-pulse" style={{ background: "#a855f7" }} />
                Available for opportunities · 2025
              </div>

              {/* Name */}
              <h1
                className="font-black leading-[0.88] tracking-tight mb-6"
                style={{ fontSize: "clamp(3.5rem,8vw,6.5rem)" }}
              >
                <span className="block" style={{ color: "#f1f0ff" }}>Alex</span>
                <span
                  className="block"
                  style={{
                    background: "linear-gradient(135deg,#a855f7 0%,#ec4899 55%,#818cf8 100%)",
                    WebkitBackgroundClip: "text",
                    WebkitTextFillColor: "transparent",
                  }}
                >
                  Chen
                </span>
              </h1>

              {/* Typewriter */}
              <p className="text-xl md:text-2xl font-light mb-3 leading-snug" style={{ color: "#c4b5fd" }}>
                <TypewriterText words={["ML Engineer", "Data Scientist", "Open Source Builder", "AI Researcher"]} />
              </p>

              <p className="text-base mb-10 leading-relaxed" style={{ color: "#5b5a7e" }}>
                Building the bridge between{" "}
                <span style={{ color: "#a855f7", fontWeight: 600 }}>Data</span> and{" "}
                <span style={{ color: "#ec4899", fontWeight: 600 }}>Deployment</span>.
                Turning research into reliable production systems.
              </p>

              {/* Buttons */}
              <div className="flex flex-wrap gap-3 mb-12">
                <a
                  href="https://github.com"
                  target="_blank" rel="noreferrer"
                  className="flex items-center gap-2.5 px-5 py-3 rounded-xl text-sm font-semibold transition-all duration-200"
                  style={{ background: "#12111f", border: "1px solid #2a2540", color: "#c4b5fd" }}
                  onMouseEnter={(e) => { e.currentTarget.style.background = "#1e1b33"; e.currentTarget.style.borderColor = "#a855f750"; }}
                  onMouseLeave={(e) => { e.currentTarget.style.background = "#12111f"; e.currentTarget.style.borderColor = "#2a2540"; }}
                >
                  <Github size={15} />
                  GitHub
                  <ExternalLink size={11} style={{ color: "#4b4870" }} />
                </a>
                <a
                  href="https://linkedin.com"
                  target="_blank" rel="noreferrer"
                  className="flex items-center gap-2.5 px-5 py-3 rounded-xl text-sm font-bold transition-all duration-200"
                  style={{
                    background: "linear-gradient(135deg,#7c3aed,#a855f7)",
                    color: "white",
                    boxShadow: "0 4px 24px #a855f740",
                  }}
                  onMouseEnter={(e) => { e.currentTarget.style.boxShadow = "0 8px 32px #a855f770"; e.currentTarget.style.transform = "translateY(-1px)"; }}
                  onMouseLeave={(e) => { e.currentTarget.style.boxShadow = "0 4px 24px #a855f740"; e.currentTarget.style.transform = "none"; }}
                >
                  <Linkedin size={15} /> LinkedIn
                </a>
              </div>

              {/* Stats */}
              <div
                className="inline-grid grid-cols-3 gap-8 px-6 py-4 rounded-2xl"
                style={{ background: "#12111f", border: "1px solid #2a2540" }}
              >
                <Stat value={6} label="Projects" />
                <Stat value={3} label="Internships" />
                <Stat value={2} label="Years Exp" />
              </div>
            </div>

            {/* RIGHT — Visual card */}
            <div className="ar hidden md:flex flex-col gap-4">
              <div
                className="rounded-2xl p-6 relative overflow-hidden"
                style={{
                  background: "linear-gradient(135deg,#1a1730 0%,#110f22 100%)",
                  border: "1px solid #2d1f5e",
                  boxShadow: "0 24px 80px #7c3aed1a",
                }}
              >
                {/* inner glows */}
                <div
                  className="absolute top-0 right-0 rounded-full blur-[60px] pointer-events-none"
                  style={{ width: 200, height: 200, background: "#a855f725" }}
                />
                <div
                  className="absolute bottom-0 left-0 rounded-full blur-[40px] pointer-events-none"
                  style={{ width: 140, height: 140, background: "#ec489918" }}
                />

                <div className="relative z-10">
                  {/* Card header */}
                  <div className="flex items-center justify-between mb-5">
                    <div className="flex items-center gap-2">
                      <BrainCircuit size={17} style={{ color: "#a855f7" }} />
                      <span className="text-xs font-mono font-bold uppercase tracking-widest" style={{ color: "#a855f7" }}>
                        neural.profile
                      </span>
                    </div>
                    <div className="flex gap-1.5">
                      {["#ef4444", "#f59e0b", "#22c55e"].map((c) => (
                        <div key={c} className="w-2.5 h-2.5 rounded-full" style={{ background: c }} />
                      ))}
                    </div>
                  </div>

                  {/* Fake terminal */}
                  <div className="space-y-2 font-mono text-xs mb-5">
                    {[
                      { p: ">>", t: "import torch, transformers", c: "#c084fc" },
                      { p: ">>", t: "model = AutoModel.from_pretrained()", c: "#86efac" },
                      { p: ">>", t: "pipeline = MLflowPipeline()", c: "#67e8f9" },
                      { p: ">>", t: "accuracy: 99.3%  latency: 4.8ms ✓", c: "#fbbf24" },
                    ].map((line, i) => (
                      <div key={i} className="flex gap-2">
                        <span style={{ color: "#3b3a58" }}>{line.p}</span>
                        <span style={{ color: line.c }}>{line.t}</span>
                      </div>
                    ))}
                  </div>

                  {/* Tech chips */}
                  <div className="flex flex-wrap gap-2">
                    {["PyTorch", "MLflow", "FastAPI", "Kafka", "FAISS", "Docker"].map((t) => (
                      <span
                        key={t}
                        className="px-2.5 py-1 rounded-lg text-[11px] font-mono font-medium"
                        style={{ background: "#1e1b33", color: "#c4b5fd", border: "1px solid #3b2f6a" }}
                      >
                        {t}
                      </span>
                    ))}
                  </div>
                </div>
              </div>

              {/* Mini stat cards */}
              <div className="grid grid-cols-2 gap-4">
                {[
                  { icon: Sparkles, label: "Models Deployed", val: "12+", color: "#a855f7" },
                  { icon: Zap, label: "Avg Latency", val: "<5ms", color: "#ec4899" },
                ].map(({ icon: Icon, label, val, color }) => (
                  <div
                    key={label}
                    className="rounded-xl p-4"
                    style={{ background: "#12111f", border: "1px solid #2a2540" }}
                  >
                    <Icon size={16} style={{ color }} className="mb-2" />
                    <div className="text-xl font-black font-mono" style={{ color }}>{val}</div>
                    <div className="text-[10px] uppercase tracking-widest mt-0.5" style={{ color: "#4b4870" }}>{label}</div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Scroll caret */}
        <a
          href="#skills"
          className="absolute bottom-8 left-1/2 -translate-x-1/2 animate-bounce transition-colors"
          style={{ color: "#2d2b52" }}
          onMouseEnter={(e) => (e.currentTarget.style.color = "#a855f7")}
          onMouseLeave={(e) => (e.currentTarget.style.color = "#2d2b52")}
        >
          <ChevronDown size={24} />
        </a>
      </section>

      {/* ══ SKILLS ══════════════════════════════════════════════ */}
      <section id="skills" className="py-24 px-6 relative">
        <div
          className="pointer-events-none absolute inset-0"
          style={{
            backgroundImage: "radial-gradient(circle,#a855f7 1px,transparent 1px)",
            backgroundSize: "40px 40px",
            opacity: 0.04,
          }}
        />
        <div className="max-w-6xl mx-auto relative z-10">
          <SectionHeader
            num="01" label="Skills" accent="#a855f7"
            title={<>Technical <span style={{ color: "#a855f7" }}>Proficiency</span></>}
            sub="A self-assessed map of my core competencies across the ML engineering stack."
          />
          <div className="grid md:grid-cols-2 gap-12 items-center">
            {/* Radar chart */}
            <div
              className="relative rounded-2xl p-6"
              style={{ background: "#12111f", border: "1px solid #2a2540", height: 380, boxShadow: "0 0 60px #a855f710" }}
            >
              <div
                className="absolute inset-0 rounded-2xl pointer-events-none"
                style={{ background: "radial-gradient(circle at 50% 40%,#a855f708,transparent 70%)" }}
              />
              <ResponsiveContainer width="100%" height="100%">
                <RadarChart data={SKILLS} margin={{ top: 10, right: 20, bottom: 10, left: 20 }}>
                  <PolarGrid stroke="#2a2540" strokeDasharray="3 3" />
                  <PolarAngleAxis dataKey="subject" tick={{ fill: "#8b8aae", fontSize: 12, fontFamily: "monospace" }} />
                  <PolarRadiusAxis angle={30} domain={[0, 100]} tick={{ fill: "#3b3a58", fontSize: 10 }} axisLine={false} />
                  <Tooltip content={<CustomTooltip />} />
                  <Radar
                    name="Skills" dataKey="A"
                    stroke="#a855f7" fill="#a855f7" fillOpacity={0.15}
                    strokeWidth={2} dot={{ r: 4, fill: "#a855f7", strokeWidth: 0 }}
                    isAnimationActive animationBegin={200} animationDuration={1200}
                  />
                </RadarChart>
              </ResponsiveContainer>
            </div>

            {/* Skill bars */}
            <div className="space-y-5">
              {[
                { label: "Data Engineering", val: 88, icon: Database, color: "#a855f7" },
                { label: "Model Architecture", val: 82, icon: BrainCircuit, color: "#ec4899" },
                { label: "Mathematical Theory", val: 75, icon: Cpu, color: "#818cf8" },
                { label: "Backend Dev", val: 78, icon: Server, color: "#06b6d4" },
                { label: "Frontend Dev", val: 70, icon: Code2, color: "#f472b6" },
              ].map(({ label, val, icon: Icon, color }) => (
                <div key={label}>
                  <div className="flex items-center justify-between mb-2">
                    <div className="flex items-center gap-2">
                      <Icon size={14} style={{ color }} />
                      <span className="text-sm font-medium" style={{ color: "#c4b5fd" }}>{label}</span>
                    </div>
                    <span className="text-xs font-mono" style={{ color: "#4b4870" }}>{val}%</span>
                  </div>
                  <div className="h-1.5 rounded-full overflow-hidden" style={{ background: "#1e1b33" }}>
                    <div
                      className="h-full rounded-full transition-all duration-1000 delay-300"
                      style={{ width: `${val}%`, background: `linear-gradient(90deg,${color}80,${color})`, boxShadow: `0 0 8px ${color}50` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* ══ PROJECTS ════════════════════════════════════════════ */}
      <section id="projects" className="py-24 px-6" style={{ background: "#0d0c1a" }}>
        <div className="max-w-6xl mx-auto">
          <SectionHeader
            num="02" label="Projects" accent="#ec4899"
            title={<>What I've <span style={{ color: "#ec4899" }}>Built</span></>}
            sub="A selection of ML systems, data pipelines, and tooling from research to production."
          />
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-5">
            {PROJECTS.map((p, i) => <ProjectCard key={p.title} project={p} idx={i} />)}
          </div>
        </div>
      </section>

      {/* ══ TIMELINE ════════════════════════════════════════════ */}
      <section id="timeline" className="py-24 px-6 relative">
        <div
          className="pointer-events-none absolute inset-0"
          style={{
            backgroundImage: "radial-gradient(circle,#a855f7 1px,transparent 1px)",
            backgroundSize: "40px 40px",
            opacity: 0.04,
          }}
        />
        <div className="max-w-2xl mx-auto relative z-10">
          <SectionHeader
            num="03" label="Journey" accent="#818cf8"
            title={<>Education & <span style={{ color: "#818cf8" }}>Experience</span></>}
          />
          {TIMELINE.map((item, i) => (
            <TimelineItem key={i} item={item} last={i === TIMELINE.length - 1} />
          ))}
        </div>
      </section>

      {/* ══ CONTACT / FOOTER ════════════════════════════════════ */}
      <footer
        id="contact"
        className="py-20 px-6 relative overflow-hidden"
        style={{ background: "#07070f", borderTop: "1px solid #1a1730" }}
      >
        <div
          className="pointer-events-none absolute top-0 left-1/2 -translate-x-1/2 blur-[100px]"
          style={{ width: 500, height: 200, background: "radial-gradient(ellipse,#a855f7,transparent 70%)", opacity: 0.18 }}
        />
        <div className="max-w-6xl mx-auto relative z-10">
          <div className="text-center mb-12">
            <div
              className="inline-flex items-center justify-center w-14 h-14 rounded-2xl mb-6"
              style={{ background: "#1e1b33", border: "1px solid #7c3aed40" }}
            >
              <Mail size={22} style={{ color: "#a855f7" }} />
            </div>
            <h2 className="text-3xl md:text-5xl font-black mb-4" style={{ color: "#f1f0ff" }}>
              Let's <span style={{ color: "#a855f7" }}>Connect</span>
            </h2>
            <p className="max-w-md mx-auto mb-8 text-sm leading-relaxed" style={{ color: "#5b5a7e" }}>
              Actively looking for ML engineering and data science roles. Whether you have a
              full-time opening, a research collaboration, or just want to geek out — reach out.
            </p>
            <a
              href="mailto:alex@example.com"
              className="inline-flex items-center gap-3 px-8 py-4 rounded-xl font-bold text-sm transition-all duration-200"
              style={{
                background: "linear-gradient(135deg,#7c3aed,#a855f7)",
                color: "white",
                boxShadow: "0 4px 32px #a855f750",
              }}
              onMouseEnter={(e) => { e.currentTarget.style.boxShadow = "0 8px 48px #a855f770"; e.currentTarget.style.transform = "translateY(-2px)"; }}
              onMouseLeave={(e) => { e.currentTarget.style.boxShadow = "0 4px 32px #a855f750"; e.currentTarget.style.transform = "none"; }}
            >
              <Mail size={16} />
              alex@example.com
              <ArrowUpRight size={14} style={{ opacity: 0.7 }} />
            </a>
          </div>

          <div className="flex items-center justify-center gap-4 mb-10">
            {[
              { icon: Github, label: "GitHub", href: "https://github.com" },
              { icon: Linkedin, label: "LinkedIn", href: "https://linkedin.com" },
            ].map(({ icon: Icon, label, href }) => (
              <a
                key={label}
                href={href}
                target="_blank" rel="noreferrer"
                className="flex items-center gap-2 px-4 py-2 rounded-lg text-sm transition-all duration-200"
                style={{ border: "1px solid #2a2540", color: "#4b4870" }}
                onMouseEnter={(e) => { e.currentTarget.style.borderColor = "#a855f750"; e.currentTarget.style.color = "#c4b5fd"; }}
                onMouseLeave={(e) => { e.currentTarget.style.borderColor = "#2a2540"; e.currentTarget.style.color = "#4b4870"; }}
              >
                <Icon size={14} />
                {label}
              </a>
            ))}
          </div>

          <div
            className="border-t pt-8 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs font-mono"
            style={{ borderColor: "#1a1730", color: "#2d2b52" }}
          >
            <span>© 2025 Alex Chen · Built with React + Tailwind.</span>
            <span className="flex items-center gap-1.5">
              <span className="w-1.5 h-1.5 rounded-full animate-pulse" style={{ background: "#a855f7" }} />
              Open to work
            </span>
          </div>
        </div>
      </footer>
    </div>
  );
}
