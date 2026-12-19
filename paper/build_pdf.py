"""Build paper/Journal_Manuscript.pdf from the manuscript content.

This is a lightweight fallback for environments without a LaTeX engine.
The authoritative source is paper/main.tex (import it into Overleaf for the
journal-formatted version); this script produces a readable compiled PDF that
can be committed alongside the LaTeX source.

    pip install reportlab
    python paper/build_pdf.py
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    HRFlowable,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

OUT = Path(__file__).with_name("Journal_Manuscript.pdf")

styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    "PaperTitle", parent=styles["Title"], fontSize=15, leading=19,
    textColor=colors.HexColor("#0f172a"), spaceAfter=8,
)
author_style = ParagraphStyle(
    "Author", parent=styles["Normal"], fontSize=9.5, alignment=TA_CENTER,
    textColor=colors.HexColor("#334155"), spaceAfter=2,
)
section_style = ParagraphStyle(
    "Section", parent=styles["Heading2"], fontSize=11, leading=14,
    spaceBefore=12, spaceAfter=5, textColor=colors.HexColor("#1e3a8a"),
)
sub_style = ParagraphStyle(
    "Sub", parent=styles["Heading3"], fontSize=9.5, leading=12,
    spaceBefore=8, spaceAfter=3, textColor=colors.HexColor("#1e40af"),
)
body_style = ParagraphStyle(
    "Body", parent=styles["BodyText"], fontSize=8.6, leading=11.6,
    alignment=TA_JUSTIFY, spaceAfter=5,
)
abstract_style = ParagraphStyle(
    "Abstract", parent=body_style, leftIndent=10, rightIndent=10,
    fontSize=8.4, leading=11,
)
caption_style = ParagraphStyle(
    "Caption", parent=styles["Normal"], fontSize=7.8, leading=10,
    textColor=colors.HexColor("#475569"), spaceBefore=3,
)
code_style = ParagraphStyle(
    "Code", parent=styles["Code"], fontSize=7.2, leading=9,
    backColor=colors.HexColor("#f1f5f9"), borderPadding=5,
    textColor=colors.HexColor("#0f172a"),
)
ref_style = ParagraphStyle(
    "Ref", parent=body_style, fontSize=8, leading=10.5, spaceAfter=4,
)

story = []


def h1(text):
    story.append(Paragraph(text, section_style))


def h2(text):
    story.append(Paragraph(text, sub_style))


def p(text):
    story.append(Paragraph(text, body_style))


def bullets(items):
    story.append(ListFlowable(
        [ListItem(Paragraph(item, body_style), leftIndent=8) for item in items],
        bulletType="bullet", start="•", leftIndent=12,
    ))
    story.append(Spacer(1, 3))


def code(text):
    story.append(Preformatted(text, code_style))


# ---------------- Title block ----------------
story.append(Paragraph(
    "SMOTE-Balanced MLP Intrusion Detection and Prevention Integrated into a "
    "Multi-Service DevOps Pipeline on AWS EC2",
    title_style,
))
story.append(Paragraph("Rimsha Ejaz &mdash; Roll No. 232045, BSSE-VII-A", author_style))
story.append(Paragraph("Capstone Project, Semester VII, Fall 2026 &middot; December 2026", author_style))
story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#94a3b8"), spaceBefore=6, spaceAfter=8))

# ---------------- Abstract ----------------
h1("Abstract")
p("Network intrusion datasets such as UNSW-NB15 are strongly imbalanced across "
  "attack categories, so classifiers trained without balancing bias toward the "
  "majority <i>Normal</i> class and under-detect minority attacks. At the same "
  "time, research models rarely leave the notebook: they are seldom shipped as "
  "reproducible, automated, cloud-hosted <i>prevention</i> systems. This work "
  "combines a SMOTE-balanced Multilayer Perceptron (MLP) classifier with a "
  "production-style multi-service stack. A 23-numeric plus 3-categorical "
  "feature contract feeds an imputation&ndash;scaling&ndash;one-hot&ndash;SMOTE&ndash;MLP "
  "pipeline exported as a single model bundle. A Flask inference microservice "
  "returns an explicit prevention decision (<font face='Courier'>prediction</font>, "
  "<font face='Courier'>blocked</font>, <font face='Courier'>action</font>); a "
  "PHP/Composer API tier orchestrates inference, CORS, sessions and result "
  "persistence; and an Angular application exposes the research and user flows. "
  "Independent backend and frontend CI pipelines feed a combined end-to-end "
  "gate, after which the stack is deployed to AWS EC2 with a least-privilege "
  "Security Group and configured idempotently with Ansible. The paper documents "
  "the architecture and a reproducibility procedure so the experiment can be "
  "rebuilt from one command.")

code(
    "Browser (Angular) --HTTP--> PHP REST API --Docker net--> Flask ML service\n"
    "      |                         |                            |\n"
    "   port 4200                port 8080                     port 5000\n"
    "      +-------- compose.yaml: single bridge network 'nids_net' ------+"
)
story.append(Paragraph("Figure 1. Multi-tier request path; the browser never calls the ML service directly.", caption_style))

# ---------------- Introduction ----------------
h1("1. Introduction")
p("Intrusion detection is a canonical imbalanced classification problem. In the "
  "UNSW-NB15 benchmark [1], <i>Normal</i> traffic dominates the capture while "
  "families such as Worms and Shellcode are exceedingly rare. Zoghi and Serpen "
  "[2] identify class imbalance and class overlap as the two principal defects "
  "of the dataset and recommend corrective treatment before training. A "
  "classifier that ignores this skew obtains a deceptively high accuracy while "
  "missing the very events a security operator cares about.")
p("The second gap is engineering rather than statistical. Published models are "
  "commonly delivered as standalone notebooks with no automated tests, no "
  "container packaging, no continuous-integration gate and no public "
  "deployment, so the reported result cannot be independently reproduced. This "
  "project addresses both gaps together: it balances the data with SMOTE and "
  "embeds the resulting model in a CI-gated, containerized, cloud-hosted "
  "detection <i>and prevention</i> service.")
p("The contributions are deliberately kept distinct: (i) a <b>research "
  "contribution</b> &mdash; a SMOTE-balanced MLP multi-class classifier for a "
  "six-class UNSW-NB15 subset with an explicit prevention decision layer; and "
  "(ii) a <b>systems contribution</b> &mdash; a reproducible multi-service "
  "DevOps pipeline (PHP + Python + Angular, Docker Compose, three GitHub "
  "Actions workflows, AWS EC2 deployment, idempotent Ansible configuration).")

# ---------------- Related work ----------------
h1("2. Related Work")
p("Moustafa and Slay [1] introduced UNSW-NB15 using IXIA PerfectStorm traffic "
  "captured as 100 GB of pcaps and reduced to 49 features with Argus and "
  "Bro-IDS; the release contains 2,540,044 records with a standard partition "
  "of 175,341 training and 82,332 testing rows. The official page prescribes "
  "five citations [1]&ndash;[5]. More et al. [7] provide an open-access "
  "comparison of logistic regression, SVM, decision trees and random forests on "
  "the same data, reporting a best random-forest F1 of 97.80%. SMOTE-based "
  "treatment of network-intrusion imbalance is well established [8], and "
  "SMOTE+MLP combinations have been reported on UNSW-NB15 with accuracy around "
  "79.6% [9], a fair comparator for the present results.")

# ---------------- Data ----------------
h1("3. Data and Preprocessing")
h2("3.1 Dataset and class scope")
p("The model is trained through the reformatted Hugging Face mirror "
  "<font face='Courier'>lacg030175/UNSW-NB15</font> (configuration "
  "<font face='Courier'>temporal</font>), derived from the official CSVs [10]. "
  "Six classes are retained &mdash; Normal, Generic, Exploits, Fuzzers, DoS and "
  "Reconnaissance &mdash; and the four rare families Analysis, Backdoor, "
  "Shellcode and Worms are excluded, mirroring the baseline study.")
h2("3.2 Feature contract")
p("Twenty-three numeric features (e.g. <font face='Courier'>dur</font>, "
  "<font face='Courier'>rate</font>, <font face='Courier'>sbytes</font>, "
  "<font face='Courier'>sttl</font>, <font face='Courier'>tcprtt</font>, the "
  "<font face='Courier'>ct_*</font> counters) and three categorical features "
  "(<font face='Courier'>proto</font>, <font face='Courier'>service</font>, "
  "<font face='Courier'>state</font>) are used. Numeric columns are "
  "median-imputed and standard scaled; categorical columns are "
  "most-frequent-imputed and one-hot encoded with "
  "<font face='Courier'>handle_unknown='ignore'</font>.")
h2("3.3 Balancing and model")
p("SMOTE is placed inside an <font face='Courier'>imblearn.Pipeline</font> with "
  "<font face='Courier'>random_state=42</font>. Because the pipeline applies "
  "the sampler only during <font face='Courier'>fit()</font>, synthetic "
  "minority rows never contaminate the test set or the inference path &mdash; "
  "a subtle but important correctness property. The classifier is an "
  "<font face='Courier'>MLPClassifier</font> with two hidden layers of 128 "
  "units, ReLU activation, Adam solver, initial learning rate 3&times;10<sup>-4</sup>, "
  "batch size 64, <font face='Courier'>max_iter=300</font> and early stopping. "
  "All artefacts (pipeline, class order, feature lists and categorical levels) "
  "are serialised into <font face='Courier'>model_bundle.joblib</font>.")

# ---------------- Architecture ----------------
h1("4. System Architecture, DevOps Pipeline &amp; Reproducibility")
h2("4.1 Multi-tier service design")
p("The browser talks only to the PHP REST API; the PHP tier validates input, "
  "manages bearer-token sessions, persists detection results and forwards "
  "feature vectors to the Flask ML microservice over a private Docker bridge "
  "network named <font face='Courier'>nids_net</font>. Only ports 4200 "
  "(Angular), 8080 (PHP) and 5000 (ML) are published to the host; inter-tier "
  "traffic never leaves the bridge. CORS is configured through the "
  "<font face='Courier'>CORS_ALLOWED_ORIGIN</font> variable and all runtime "
  "settings live in <font face='Courier'>.env</font>, with "
  "<font face='Courier'>.env.example</font> committed as the template.")
h2("4.2 Continuous integration and the E2E gate")
p("Two independent workflows isolate failures: <font face='Courier'>backend-ci.yml</font> "
  "installs Composer dependencies, runs <font face='Courier'>php -l</font>, "
  "PHPStan (level 5) and PHPUnit; <font face='Courier'>frontend-ci.yml</font> "
  "runs TypeScript checks, headless Karma unit tests and a production Angular "
  "build. A third workflow, <font face='Courier'>integration-e2e.yml</font>, "
  "launches the complete stack with <font face='Courier'>docker compose up -d "
  "--build</font> and executes a gate asserting: PHP health, ML reachability, "
  "catalogue list/detail, register/login/identity, a prediction returned "
  "through PHP, an explicit prevention decision, result verification and "
  "Angular UI reachability. Deployment runs only after this gate succeeds, so "
  "a red E2E run cannot ship to production.")
h2("4.3 Cloud deployment and configuration management")
p("The stack is deployed to an Ubuntu EC2 instance protected by a "
  "least-privilege Security Group: SSH (22) restricted to the maintainer IP, "
  "HTTP/HTTPS (80/443) and the three application ports. Docker Engine and the "
  "Compose plugin are installed on the instance and the repository is started "
  "with the same single command used locally. Ansible targets the three "
  "running containers via <font face='Courier'>ansible_connection=docker</font>; "
  "<font face='Courier'>install_monitoring.yml</font> installs and verifies "
  "<font face='Courier'>htop</font>, <font face='Courier'>curl</font> and "
  "<font face='Courier'>net-tools</font> idempotently across Alpine and Debian "
  "images in one play.")
h2("4.4 Reproducibility procedure")
code(
    "git clone <repository-url> && cd semester-research-devops\n"
    "cp .env.example .env\n"
    "docker compose up -d --build        # whole stack, one command\n"
    "python scripts/e2e_check.py         # combined verification\n"
    "python ml-service/train_model.py    # retrain; regenerates the bundle\n"
    "ansible-playbook -i ansible/inventory.ini ansible/install_monitoring.yml"
)

story.append(PageBreak())

# ---------------- Results ----------------
h1("5. Results and Honest Reporting")
p("The currently saved model bundle comes from an <i>interrupted</i> training "
  "run. Its metrics are reported as current/interrupted-run values only: "
  "accuracy 0.6990, weighted F1 0.7326 and macro F1 0.6307. These numbers must "
  "not be presented as final results until "
  "<font face='Courier'>train_model.py</font> is rerun to completion; doing so "
  "also refreshes the sample files and bundle so the paper, README and "
  "deployment stay consistent. The lower accuracy relative to the 97.80% "
  "random forest of [7] is attributable to the interrupted optimisation and to "
  "the harder six-class, SMOTE-resampled setting.")

tbl = Table(
    [
        ["Metric", "Current (interrupted run)"],
        ["Accuracy", "0.6990"],
        ["Weighted F1", "0.7326"],
        ["Macro F1", "0.6307"],
    ],
    colWidths=[7 * cm, 7 * cm],
)
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e3a8a")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 8.5),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#94a3b8")),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f1f5f9")]),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(tbl)
story.append(Paragraph("Table 1. Current metrics from the interrupted training run (not final).", caption_style))

# ---------------- Conclusion ----------------
h1("6. Conclusion")
p("A SMOTE-balanced MLP intrusion detection and prevention model was "
  "integrated into a complete multi-service DevOps pipeline. The design "
  "separates the research contribution from the systems contribution, enforces "
  "quality with three GitHub Actions workflows, deploys to AWS EC2 and "
  "configures containers idempotently with Ansible. The documented procedure "
  "makes the experiment reproducible from a single command, which is the "
  "primary engineering outcome.")

# ---------------- References ----------------
h1("References")
references = [
    "[1] N. Moustafa and J. Slay, “UNSW-NB15: A Comprehensive Data Set for Network Intrusion Detection Systems,” in Proc. MilCIS, Canberra, 2015, pp. 1–6, doi:10.1109/MilCIS.2015.7348942.",
    "[2] Z. Zoghi and G. Serpen, “UNSW-NB15 Computer Security Dataset: Analysis through Visualization,” arXiv:2101.05067, 2021.",
    "[3] N. Moustafa and J. Slay, “The Evaluation of Network Anomaly Detection Systems,” Inf. Sec. J., vol. 25, no. 1, pp. 18–31, 2016.",
    "[4] N. Moustafa, G. Creech and J. Slay, “Novel Geometric Area Analysis Technique for Anomaly Detection,” IEEE Trans. Big Data, 2017.",
    "[5] N. Moustafa et al., “Big Data Analytics for Intrusion Detection System,” in Data Analytics and Decision Support for Cybersecurity, Springer, 2017, pp. 127–156.",
    "[6] N. Moustafa, “Designing an Online and Reliable Statistical Anomaly Detection Framework,” PhD thesis, UNSW Canberra, 2017.",
    "[7] S. More, M. Idrissi, H. Mahmoud and A. T. Asyhari, “Enhanced Intrusion Detection Systems Performance with UNSW-NB15 Data Analysis,” Algorithms, vol. 17, no. 2, art. 64, 2024.",
    "[8] “Benchmarking KDD-99 Alternatives with SMOTE on UNSW-NB15,” arXiv:1811.05372, 2018.",
    "[9] “Machine learning for network intrusion detection: a comparative study with SMOTE-based balancing,” PeerJ Comput. Sci., art. 1580, 2023.",
    "[10] UNSW Canberra, “UNSW-NB15 Dataset,” 2015. [Online]. Available: https://research.unsw.edu.au/projects/unsw-nb15-dataset. doi:10.26190/5d7ac5b1e8485.",
]
for ref in references:
    story.append(Paragraph(ref, ref_style))

story.append(Spacer(1, 10))
story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#cbd5e1")))
story.append(Paragraph(
    "Authoritative LaTeX source: paper/main.tex and paper/references.bib "
    "(import into Overleaf for journal formatting). This PDF was generated by "
    "paper/build_pdf.py as a committed compiled artifact.",
    caption_style,
))

doc = SimpleDocTemplate(
    str(OUT), pagesize=A4,
    leftMargin=1.8 * cm, rightMargin=1.8 * cm,
    topMargin=1.7 * cm, bottomMargin=1.7 * cm,
    title="SMOTE-Balanced MLP IDPS on a Multi-Service DevOps Pipeline",
    author="Rimsha Ejaz (232045)",
    subject="Capstone Project, Semester VII, Fall 2026",
)


def footer(canvas, doc_):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.drawString(1.8 * cm, 1 * cm, "Rimsha Ejaz · 232045 · BSSE-VII-A")
    canvas.drawRightString(A4[0] - 1.8 * cm, 1 * cm, f"Page {doc_.page}")
    canvas.restoreState()


doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes)")
