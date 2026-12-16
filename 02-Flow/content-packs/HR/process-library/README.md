# HR Process Library: process replay index

Every process drawn as a summary-level swimlane in the SAP SuccessFactors process-library replay pages, listed in a table that pastes straight into Notion (copy a table, paste into a Notion page) and mapped to the 12 HR streams of the Human Capital Capability Academy.

- **159 processes** in 15 areas. Payroll (MHR-50, 13 processes) was built earlier and belongs to HR07; it is not repeated here.
- Source of names, events and participants: SAP SuccessFactors process library, Process Summaries, © SAP SE. The pages show events and participants only. The PDFs have no step-by-step activities, so none are drawn.
- **The stream mapping is a proposed learning-design mapping** (an area goes to the stream it fits best, with an optional second stream). It is not part of the SAP source. Change it in `processes.csv` if you disagree.
- Live pages: https://nbnayak88.github.io/hcm-capability-academy/process-replay/
- Machine-readable version with inputs and outputs: [processes.csv](./processes.csv) (import it into a Notion database for filtering by stream).

## Area to stream map

| Stream | Stream name | Area (code) | Processes | Also relevant to | Live page |
|---|---|---|---|---|---|
| HR01 | Autonomous Workforce Foundations | Organizational Management (MHR-10) | 5 | - | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/organizational-management/) |
| HR01 | Autonomous Workforce Foundations | HR Administration (MHR-20) | 26 | HR10 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/hr-administration/) |
| HR01 | Autonomous Workforce Foundations | HR Supporting Processes (MHR-140) | 4 | HR12 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/hr-supporting-processes/) |
| HR02 | Autonomous Talent Acquisition | Recruiting (MHR-60) | 18 | - | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/recruiting/) |
| HR02 | Autonomous Talent Acquisition | SmartRecruiters (MHR-65) | 13 | HR11 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/smartrecruiters/) |
| HR02 | Autonomous Talent Acquisition | Onboarding (MHR-70) | 13 | HR10 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/onboarding/) |
| HR03 | High-Performance Organizations | Performance and Goals (MHR-80) | 6 | HR05 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/performance-and-goals/) |
| HR04 | Growth Leadership | Career and Talent Development (MHR-100) | 17 | HR06 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/career-and-talent-development/) |
| HR05 | Rewards and Performance Excellence | Benefits (MHR-40) | 3 | - | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/benefits/) |
| HR05 | Rewards and Performance Excellence | Compensation (MHR-90) | 14 | - | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/compensation/) |
| HR06 | Continuous Learning and Mobility | Learning (MHR-110) | 20 | HR04 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/learning/) |
| HR08 | Workforce Time and Operations | Time and Attendance (MHR-30) | 10 | HR07 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/time-and-attendance/) |
| HR10 | Digital Employee Experience | Employee Experience (MHR-120) | 4 | HR03 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/employee-experience/) |
| HR10 | Digital Employee Experience | Service Center (MHR-130) | 3 | HR01 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/service-center/) |
| HR12 | Connected HR Enterprises | Release Management (GOV-10) | 3 | HR11 | [open](https://nbnayak88.github.io/hcm-capability-academy/process-replay/release-management/) |
| HR07 | Autonomous Payroll Enterprises | Payroll (MHR-50), built earlier | 13 | HR08 | published separately |
| HR09 | Workforce Intelligence | no area in the process library | 0 | | cross-cutting: reporting and analytics on every process above |
| HR11 | AI-Powered HR Enterprises | no area in the process library | 0 | | cross-cutting: AI applies on top of every process above |

## Processes by stream

### HR01 Autonomous Workforce Foundations

**Organizational Management** (MHR-10), also relevant to none. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/organizational-management/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-10-10-10 | Position Management | Create New Position | Need For New Position Confirmed | Request Withdrawn; New Position Created | Line Manager; Next Level Manager; Organization Design Administrator |
| MHR-10-10-20 | Position Management | Update Position | Need to Update Position Identified | Position Updated | Line Manager; Organization Design Administrator |
| MHR-10-10-30 | Position Management | Deactivate Position | Need to Deactivate Position Identified | Position Updated | Line Manager; Organization Design Administrator |
| MHR-10-20-10 | Organizational Structure Management | Create/Update Foundation Element | Need for Creation or Update of Foundation Element Occurred | Rejection Notification Received; Mass Change of Foundation Elements Required; Foundation Element Created / Updated | HR Business Partner; Line Manager; Organization Design Administrator; Organization Design Specialist |
| MHR-10-20-20 | Organizational Structure Management | Execute Mass Changes for Foundation Elements | Mass Change of Foundation Elements Required | Mass Change of Foundation Elements Completed | Data Management Expert; Organization Design Administrator |

**HR Administration** (MHR-20), also relevant to HR10. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/hr-administration/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-20-10-10 | Employee Administration | Manage Hire/Rehire | Pre-Boarding Completed; Manual Hiring/Re-Hiring Needed | Learner Account Generated; No-Show Event Identified; Candidate Hired | HR Administrator; Line Manager; Payroll Administrator |
| MHR-20-10-20 | Employee Administration | Administer Internal Hire | Pre-Boarding Completed | Learner Account Generated; Employee Transferred | HR Administrator; Payroll Administrator |
| MHR-20-20-10 | Global Assignment Management | Start Global Assignment | Global Assignment Information Received | Learner Account Generated; Global Assignment Started | Global Mobility Specialist; Payroll Administrator |
| MHR-20-20-20 | Global Assignment Management | Monitor Global Assignment | X-Days Before Expected End Date of Global Assignment; Need to Update Assignment- Specific Data Occurred | End of Global Assignment Started; Notification Received; Global Assignment Extended | Employee; Global Mobility Specialist; Line Manager (Host) |
| MHR-20-20-30 | Global Assignment Management | End Global Assignment | End of Global Assignment Started | Global Assignment Ended | Global Mobility Specialist; Payroll Administrator |
| MHR-20-30-10 | Employee Administration | Update Personal Data | Notification of Expiring Work Eligibility Received; Need for Data Update Occurred | Personal Data Updated | Employee; HR Administrator |
| MHR-20-30-20 | Employee Administration | Update Employment Data (Data Change/Promotion/Demotion/Lateral Move) | Need for Data Update Occurred | Notification Received; Employment Data Updated | Employee; HR Administrator; Line Manager; Line manager (Receiving) |
| MHR-20-30-30 | Employee Administration | Manage Probation | X-Days Before the End of Probation | Decision on Involuntary Termination Taken; Management of Probation Completed | Employee; HR Administrator; Line Manager |
| MHR-20-30-40 | Employee Administration | Manage Temporary Employment | X-days before End of Temporary Employment | End of Temporary Employment Processed; Decision on Involuntary Termination Taken | Employee; HR Administrator; Line Manager |
| MHR-20-30-50 | Employee Administration | Administer Off Cycle Salary Adjustment | Need for Off Cycle Salary Adjustment Occurred | Salary Adjustment Completed | HR Administrator; HR Business Partner; Line Manager; Next Level Manager |
| MHR-20-30-60 | Employee Administration | Manage Mandatory Increases | Need to Execute Mandatory Increases Identified; Mass Change of Employee Data Completed | Mass Change of Employee Data Required; Mandatory Increases Completed | Compensation Administrator; Compensation Specialist; HR Administrator |
| MHR-20-30-70 | Employee Administration | Initiate Leave of Absence | Intention to Take LOA Occurred; Need for Employee LOA Occurred | Notification Received; LOA Initiated | Employee; HR Administrator; Line Manager |
| MHR-20-30-72 | Employee Administration | Monitor Leave of Absence | Change in LOA Situation Occurred; X-Days After Start of LOA / Before Expected End Date | Notification Received; LOA Updated | Employee; HR Administrator; Line Manager |
| MHR-20-30-74 | Employee Administration | Return From Leave of Absence | X-Days Before Expected End Date of LOA | Notification Received; Manage Leave of Absence Completed | Employee; HR Administrator; Line Manager |
| MHR-20-30-80 | Employee Administration | Manage One Time Payment | Need for One-Time Payment Occurred | One-Time Payment Completed | HR Administrator; HR Business Partner; Line Manager; Next Level Manager |
| MHR-20-30-90 | Employee Administration | Execute Mass Changes for Employee Data | Mass Change of Employee Data Required | Mass Change of Employee Data Completed | Data Management Expert; HR Administrator |
| MHR-20-40-10 | Employee Administration | Manage Termination - Voluntary | Intention to Leave Occurred; Voluntary Termination Needed | Voluntary Termination Approved | Employee; HR Administrator; Line Manager |
| MHR-20-40-20 | Employee Administration | Manage Termination - Involuntary | Decision on Involuntary Termination Taken | Involuntary Termination Approved | HR Administrator; HR Business Partner; Line Manager |
| MHR-20-40-30 | Employee Administration | Manage Termination - (Early) Retirement | Periodical Report Executed; Intention to Retire Occurred | (Early) Retirement Termination Approved; Employment Data Updated | Employee; HR Administrator; HR Business Partner; Line Manager |
| MHR-20-40-40 | Employee Administration | Manage Termination-Deathofan Employee | Employee Passed Away | Death of Employee Termination Approved | HR Administrator; HR Business Partner; Line Manager; Survivor |
| MHR-20-40-50 | Employee Administration | Manage Termination - No -Show | No-Show Event Identified | No-Show Termination Approved | HR Administrator; Line Manager |
| MHR-20-40-60 | Employee Administration | Administer Termination | Contingent Worker Assignment Ended; Voluntary Termination Approved; Involuntary Termination Approved; (Early) Retirement Termination Approved; Death of Employee Termination Approved; No-Show Termination Approved | Employee Terminated | HR Administrator |
| MHR-20-50-10 | Employee Administration | Start Contingent Worker Assignment | Contingent Staffing Need Occurred | Contingent Worker Hired | HR Administrator |
| MHR-20-50-20 | Employee Administration | Extend/End Contingent Worker Assignment | X-days before Expiration of Work Order | Work Order Extended; Manual Hiring/Re-Hiring Needed; Contingent Staffing Need Occurred; Contingent Worker Assignment Ended; Work Order Ended | Contingent Worker; HR Administrator; Line Manager |
| MHR-20-60-10 | Employee Administration | Start Concurrent Employment | Need of Concurrent Employment Occurred; Employment Data Updated | Need for Data Update Occurred; Notification Received; Concurrent Employment Started | HR Administrator; HR Business Partner; Line Manager; Line manager (Concurrent); Payroll Administrator |
| MHR-20-60-20 | Employee Administration | End Concurrent Employment | Need for the End of Concurrent Employment Occurred; Employment Data Updated | Need for Data Update Occurred; Contingent Worker Assignment Ended | HR Administrator; HR Business Partner; Line Manager; Line manager (Concurrent) |

**HR Supporting Processes** (MHR-140), also relevant to HR12. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/hr-supporting-processes/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-140-10-10 | Skills and Competencies Management | Create Attribute Library | Need to Create Attribute Library Identified | Job Architecture Reviewed; Attribute Library Created | Talent Administrator; Talent Process Owner |
| MHR-140-10-20 | Skills and Competencies Management | Update Attribute Library | Need for Creation or Update of Foundation Element Occurred | Rejection Notification Received; Attribute Library Updated | Requestor; Talent Administrator; Talent Process Owner |
| MHR-140-10-30 | Skills and Competencies Management | Review Inferred Skills | Skills Inferred to be Confirmed | Inferred Skills Confirmed | Talent Administrator; Talent Process Owner |
| MHR-140-10-40 | Skills and Competencies Management | Standardize Skills Library | Standardization of Skills Needed | Skills Standardized | Talent Administrator; Talent Process Owner |

### HR02 Autonomous Talent Acquisition

**Recruiting** (MHR-60), also relevant to none. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/recruiting/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-60-10-10 | Recruiting | Create Job Requisition | Staffing Need Occurred | Job Requisition is Posted | Hiring Manager; Recruiter |
| MHR-60-10-10-10 | Recruiting | Conduct Strategy Alignment Meeting with Hiring Manager | Job Requisition Received | Strategy Alignment Meeting Completed | Recruiter |
| MHR-60-10-15 | Recruiting | Advertize Job Requisition | Job Requisition is Posted | Job Requisition is Posted | Recruiter |
| MHR-60-10-20 | Recruiting | Create Evergreen Job Requisition | Evergreen Requisition Needs To Be Created; Candidates in Other Countries Need to be Considered | Job Requisition is Posted | Recruiter |
| MHR-60-10-30 | Recruiting | Perform Talent Search | Job Requisition is Posted | Talent Pipelines and Communities Utilized | Recruiter; Sourcing Recruiter |
| MHR-60-10-40 | Recruiting | Internal Candidate Experience | Internal Candidate Is Interested In A New Job; Open Job Identified | Job Alert Created; Candidate Added as Referral; Survey Invitation Received; Application Processed | Employee |
| MHR-60-10-40-10 | Recruiting | Screen Application Automatically | Application is Submitted | Survey Invitation Received; Application Processed; Application Automatically Rejected | Candidate |
| MHR-60-10-50 | Recruiting | External Candidate Experience | External Candidate is Interested; Employee Referral | Survey Invitation Received; Application Processed; Job Alert Created | Candidate |
| MHR-60-10-60 | Recruiting | Select Candidate | On a Regular Basis | Verbal Offer Accepted | Hiring Manager; Recruiter; Recruiting Administrator |
| MHR-60-10-60-10 | Recruiting | Perform Pre-Screening | On a Regular Basis | Candidate is Pre-Screened; Candidate to be Rejected | Recruiter |
| MHR-60-10-60-20 | Recruiting | Review Candidates | Candidate is Pre-Screened | Survey Invitation Received; Candidate Reviewed by Recruiter; Candidate to be Rejected | Candidate; Recruiter |
| MHR-60-10-60-30 | Recruiting | Confirm Candidate Shortlist | Candidate Reviewed by Recruiter | Candidate is Shortlisted; Candidate to be Rejected | Hiring Manager |
| MHR-60-10-60-40 | Recruiting | Schedule Interviews | Candidate is Shortlisted | Interviews Scheduled | Candidate; Recruiting Administrator |
| MHR-60-10-60-50 | Recruiting | Interview Candidates from Shortlist | Interviews Scheduled | Candidate is Shortlisted; Candidate is Selected; Survey Invitation Received; Candidate to be Rejected | Candidate; Hiring Manager; Recruiter |
| MHR-60-10-60-60 | Recruiting | Reject Candidate | Candidate to be Rejected; Background Check Failed | Candidate is Assigned to Other Requisition; Candidate is Rejected; Survey Invitation Received | Candidate; Recruiter |
| MHR-60-10-60-70 | Recruiting | Prepare Offer | Candidate is Selected; Background Check Failed | Pre-Offer Background Check Notification (Optional); Candidate to be Rejected; Verbal Offer Accepted; Survey Invitation Received | Candidate; Hiring Manager; Next Level Manager; Recruiter; Recruiting Administrator |
| MHR-60-10-65 | Recruiting | Manage Job Offer | Candidate is Selected; Background Check Failed | Pre-Offer Background Check Notification (Optional); Candidate to be Rejected; Verbal Offer Accepted; Survey Invitation Received | Candidate; Hiring Manager; Next Level Manager; Recruiter; Recruiting Administrator |
| MHR-60-10-70 | Recruiting | Close Recruiting Process | Verbal Offer Accepted; (Re-) Hiring Event Created in HRIS; Transfer Event Created in HRIS | Background Check Failed; Onboarding Initiated; Crossboarding Initiated; Recruiting Process Closed | Recruiter; Recruiting Administrator |

**SmartRecruiters** (MHR-65), also relevant to HR11. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/smartrecruiters/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-65-10-10 | Recruiting | Curate Talent Communities | Periodic Planning Period; Off Cycle Need to Curate a Community Identified | Talent Communities Are Being Curated; Prospect Contacted; Prospect Has Joined Community; Prospect Has Opted Out of Community | Prospect; Recruiter; Sourcing Recruiter |
| MHR-65-10-20 | Recruiting | Run Campaigns | Need to promote a hot job has occurred; Need to invite prospects to join a newly formed community; Need to maintain periodic contact has occurred; Need to promote an event has occurred; Apply to Job | Apply to Job; Email Deleted; Campaigns Have Been Used to Achieve Proactive Recruiting Goals | Prospect; Sourcing Recruiter |
| MHR-65-20-10 | Recruiting | Create Job and Use Communities | Staffing Need Occurred | Job Requisition is Posted | Hiring Manager; Recruiter |
| MHR-65-20-20 | Recruiting | Advertise Job | Job Requisition is Posted | Job Requisition is Posted | Recruiter |
| MHR-65-20-30 | Recruiting | Apply to Job for Internals | Internal Candidate Is Interested In A New Job | Job Alert Created; Survey Invitation Received; Application Processed; Candidate is Rejected; Candidate Added as Referral | Employee |
| MHR-65-20-40 | Recruiting | Apply to Job for Externals | A Talent Community Prospect Is Invited to Apply; External Candidate is Interested; Employee Referral | Survey Invitation Received; Application Processed; Candidate is Rejected; Job Alert Created | Candidate |
| MHR-65-20-50 | Recruiting | Select Candidate | Candidate Applied | Candidate is Shortlisted; Verbal Offer Accepted | Hiring Manager; Recruiter; Recruiting Administrator |
| MHR-65-20-50-10 | Recruiting | Review by Recruiter | Candidate is Pre-Screened | Survey Invitation Received; Candidate Reviewed by Recruiter; Candidate to be Rejected | Candidate; Recruiter |
| MHR-65-20-50-20 | Recruiting | Schedule Interviews | Candidate is Shortlisted | Interviews Scheduled | Candidate; Recruiting Administrator |
| MHR-65-20-50-30 | Recruiting | Interview Candidates from Shortlist | Interviews Scheduled | Survey Invitation Received; Candidate is Selected; Candidate is Shortlisted; Candidate to be Rejected | Candidate; Hiring Manager; Recruiter |
| MHR-65-20-60 | Recruiting | Manage Job Offer | Candidate is Selected; Background Check Failed | Pre-Offer Background Check Notification (Optional); Candidate to be Rejected; Survey Invitation Received; Verbal Offer Accepted | Candidate; Hiring Manager; Next Level Manager; Recruiter; Recruiting Administrator |
| MHR-65-20-70 | Recruiting | Close Recruiting Process | Verbal Offer Accepted; (Re-) Hiring Event Created in HRIS; Transfer Event Created in HRIS | Background Check Failed; Onboarding Initiated; Crossboarding Initiated; Recruiting Process Closed | Recruiter; Recruiting Administrator |
| MHR-65-20-80 | Recruiting | Reject Candidate | Candidate to be Rejected; Background Check Failed | Candidate is Assigned to Other Requisition; Candidate is Rejected; Survey Invitation Received | Candidate; Recruiter |

**Onboarding** (MHR-70), also relevant to HR10. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/onboarding/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-70-10-10 | Workforce Onboarding | Execute Pre-Day 1 Onboarding | Onboarding Initiated; Onboarding Re-Started | Data to be Confirmed; Pre-Boarding Completed | Hiring Manager; HR Administrator; New Hire |
| MHR-70-10-10-20 | Workforce Onboarding | Perform Onboarding Tasks | Onboarding Tasks Started | Onboarding Tasks Completed | Hiring Manager |
| MHR-70-10-10-30 | Workforce Onboarding | Provide Data for New Hire Onboarding | Welcome E-Mail Received | Data to be Confirmed; Onboarding Re-Started; Compliance Form Completed; Provide Data for Onboarding Completed | HR Administrator; New Hire |
| MHR-70-10-20 | Workforce Onboarding | Manage First Working Day | Within the week before First Working Day | First Working Day Ended | Buddy; Employee; HR Administrator; Line Manager |
| MHR-70-10-30 | Workforce Onboarding | Manage Post-Day 1 Onboarding | First Working Day Ended | Probation Failed; Employee Successfully Onboarded | Employee; Line Manager |
| MHR-70-20-10 | Workforce Onboarding | Execute Pre-Day 1 Internal Hire Onboarding | Onboarding Initiated; Internal Hire Processed; Voluntary Termination Approved | Internal Hire Triggered; Voluntary Termination Needed; Pre-Boarding Completed; Execute Pre-Day 1 Onboarding (MHR-70-10-10) | Employee; Global Mobility Specialist; Hiring Manager |
| MHR-70-20-10-10 | Workforce Onboarding | Review Tasks for Internal Hire Onboarding | Welcome E-Mail Received | Provide Data for Onboarding Completed | Employee |
| MHR-70-20-10-20 | Workforce Onboarding | Perform Internal Hire Onboarding Tasks | Onboarding Tasks Started | Onboarding Tasks Completed | Hiring Manager |
| MHR-70-20-20 | Workforce Onboarding | Manage First Working Day Internal Hire | 1 Day before First Working Day | First Working Day Ended | Buddy; Employee; Line Manager |
| MHR-70-20-30 | Workforce Onboarding | Manage Post-Day 1 Internal Hire Onboarding | First Working Day Ended | Employee Successfully Onboarded | Employee; Line Manager |
| MHR-70-30-10 | Offboarding Management | Manage Offboarding | Voluntary Termination Initiated; End of Temporary Employment Initiated; Leave of Absence Initiated; Involuntary Termination Initiated | End of Last Day; Offboarding for Long Leave of Absence is completed; Employee Offboarded | Employee; HR Administrator; HR Business Partner; Line Manager |
| MHR-70-30-10-20 | Offboarding Management | Complete Offboarding Tasks | Offboarding Initiation Step Started | Offboarding Tasks Completed; Notification Received; Invitation Received | Employee; Line Manager |
| MHR-70-30-10-30 | Offboarding Management | Perform Employee Offboarding Review | Offboarding E-Mail Received | Survey Invitation Received; Employee Offboarding Steps Completed | Employee |

### HR03 High-Performance Organizations

**Performance and Goals** (MHR-80), also relevant to HR05. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/performance-and-goals/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-80-10-10 | Employee Goal Management | Set and Maintain Goals | Strategic Objectives Defined; Guidelines Received | Guidelines Communicated; Goal Plan Agreed | Employee; Line Manager; Talent Process Owner; Talent Administrator |
| MHR-80-20-10 | Employee Performance Management | Continuous Performance and Feedback | Periodic Feedback and 1:1 Meeting to be Prepared | Feedback and 1:1 Meeting Completed | Employee |
| MHR-80-20-10-10 | Employee Performance Management | Conduct 1:1 Meeting | 1:1 Meeting to be Prepared | 1:1 Meeting Completed | Employee; Line Manager |
| MHR-80-20-20 | Employee Performance Management | Review Performance | Start of Year-End Review | Performance Review Completed | Employee; HR Business Partner; Line Manager; Next Level Manager; Talent Administrator |
| MHR-80-20-30 | Employee Performance Management | Manage Performance Improvement | Feedback and Coaching Session Completed; Performance Review Completed | Performance of Employee Improved; Performance of Employee Not Improved | Employee; HR Business Partner; Line Manager |
| MHR-80-20-40 | Employee Performance Management | Conduct 360 Degree Review | Need for 360 Degree Review Identified | 360 Degree Review Completed | Employee; Feedback Provider; Line Manager |

### HR04 Growth Leadership

**Career and Talent Development** (MHR-100), also relevant to HR06. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/career-and-talent-development/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-100-10-10 | Succession Management | Identify and Nominate Talents | Performance Review Completed | Talents Identified and Nominated | Employee; HR Business Partner; Line Manager |
| MHR-100-10-20 | Succession Management | Plan Succession | Succession Plans to be Reviewed; Guidelines Received | Guidelines Communicated; Succession Plans Updated; Evergreen Requisition Needs To Be Created | HR Business Partner; Line Manager; Talent Process Owner |
| MHR-100-10-30 | Succession Management | Conduct Talent Review Meeting | Talents Identified and Nominated; Guidelines Received | Guidelines Communicated; Talents and Succession Plans Confirmed | HR Business Partner; Line Manager; Next Level Manager; Talent Process Owner; Talent Administrator |
| MHR-100-20-05 | CareerDevelopment | Manage Growth Portfolio | Project Completed; First Working Day; Interesting Job Found; Feedback and 1:1 Meeting Completed; Career Development Plan to be Reviewed; Performance Goal Setting to be Prepared; Periodic Feedback and 1:1 Meeting to be Prepared; Performance Review Discussion to be Prepared; Project to be Staffed; Succession Plans to be Reviewed; Learning Consumed; Assignment Completed; Development Plan Updated and Agreed; Candidate Hired | Growth Portfolio Updated | Employee; Line Manager |
| MHR-100-20-10 | CareerDevelopment | Plan Career | Feedback and 1:1 Meeting Completed; Performance Review Completed; 360 Degree Review Completed; Growth Portfolio Updated; Target Role Added | Career Plan Reviewed | Employee; Line Manager |
| MHR-100-20-20 | CareerDevelopment | Plan Development | Talents and Succession Plans Confirmed; Feedback and 1:1 Meeting Completed; Performance Review Completed; 360 Degree Review Completed; Career Plan Reviewed; Mentoring Concluded; Learning Assignments Updated | Assign Learning (Self- Assignment); Development Plan Updated and Agreed | Employee; Line Manager |
| MHR-100-20-30 | CareerDevelopment | Manage Mentoring - Open Enrollment | Development Plan Updated and Agreed; Open-Enrollment Mentoring Program to be Created; Open Enrollment Program Launch Notification Received; Employee Signed up as Mentee | Open Enrollment Program Launched; Employee Signed up as Mentor; Mentoring Concluded | Employee; Line Manager; Mentee; Mentor; Mentoring Administrator |
| MHR-100-20-30-10 | CareerDevelopment | Create Mentoring Program | New Mentoring Program to be Created | Mentoring Program Created | Mentoring Administrator |
| MHR-100-20-30-20 | CareerDevelopment | Execute Mentoring | Mentoring Match Notification Received | Mentoring Concluded | Mentee; Mentor |
| MHR-100-20-40 | CareerDevelopment | Manage Mentoring - Supervised Program | Supervised Mentoring Program to be Created; Mentor Sign-Up Request Received; Mentee Sign-Up Request Received; Notification Received | Mentoring Program Completed; Employee Signed up as Mentor; Employee Signed up as Mentee; Mentoring Concluded | Mentee; Mentor; Mentoring Administrator |
| MHR-100-20-50 | CareerDevelopment | Manage Mentoring - Unsupervised Program | Unsupervised Mentoring Program to be Created; Notification Received; Employee Signed up as Mentee | Mentoring Program Completed; Employee Signed up as Mentor; Mentoring Concluded | Mentee; Mentor; Mentoring Administrator |
| MHR-100-30-10 | Talent Marketplace Management | Manage Assignment Types | Need For New Assignment Type Identified | Assignment Type Defined | Talent Administrator |
| MHR-100-30-20 | Talent Marketplace Management | Create an Assignment | Need to Create an Assignment Occurred | Assignment Published | Assignment Owner |
| MHR-100-30-30 | Talent Marketplace Management | Explore Opportunities | 360 Degree Review Completed; Growth Portfolio Updated; Development Plan Updated and Agreed; Feedback and 1:1 Meeting Completed; Performance Review Completed; Review of Opportunities Needed | Opportunities Reviewed; Assignment Application Submitted; Target Role Added; Learning Opportunity Identified; Employee Signed up as Mentee | Employee |
| MHR-100-30-40 | Talent Marketplace Management | Review Assignment Applications | Assignment Application Submitted | Notification Received; Assignment Accepted and Approved | Assignment Owner; Employee; Line Manager |
| MHR-100-40-10 | Group 40 | Manage Dynamic Team | Need for a Dynamic Team Occurred | Dynamic Team Set Up; Need to Create an Assignment Occurred | Dynamic Team Owner |
| MHR-100-40-20 | Group 40 | Manage Team Objectives and Key Results | Dynamic Team Set Up | Team Objectives Completed | Dynamic Team Member; Dynamic Team Owner |

### HR05 Rewards and Performance Excellence

**Benefits** (MHR-40), also relevant to none. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/benefits/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-40-10-10 | Benefits Management | Prepare Benefit and Plan | Plan of Benefits Agreed | Benefit and Plan Prepared | Benefits Administrator |
| MHR-40-10-20 | Benefits Management | Update Benefit Enrollment | Voluntary Termination Approved; Involuntary Termination Approved; (Early) Retirement Termination Approved; Death of Employee Termination Approved; No-Show Termination Approved; Benefit and Plan Prepared; (Re-) Hiring Event Created in HRIS; Employment Data Updated; Open Enrollment Started; Personal Data Updated | Benefit Enrollment Reviewed | Benefits Administrator; Employee |
| MHR-40-10-30 | Benefits Management | Claim Benefit | Need to Claim Benefits Occurred | Benefit Claim Prepared | Benefits Administrator; Employee |

**Compensation** (MHR-90), also relevant to none. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/compensation/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-90-10-10 | Compensation Management | Prepare Budgets for Salary Review | New Salary Review Cycle to be Started | Budget for Salary Review Approved | Compensation Committee; Compensation Specialist |
| MHR-90-10-20 | Compensation Management | Prepare Salary Review | Budget for Salary Review Approved | Salary Review Started; Compensation Planners Notified | Compensation Administrator; Compensation Committee; Compensation Specialist |
| MHR-90-10-30 | Compensation Management | Execute Salary Review | Salary Review Started; Compensation Planners Notified | Salary Review Completed; Employees Informed on Outcome of Salary Review | Compensation Administrator; Compensation Committee; Compensation Planner; Compensation Specialist; Next Level Compensation Planner |
| MHR-90-20-10 | Compensation Management | Design and Set-Up Incentive Plan | Annual Update of Incentive Program is Due | Incentive Plan Set-Up Completed | Compensation Administrator; Compensation Committee; Compensation Specialist |
| MHR-90-20-20 | Compensation Management | Forecast Incentive Payments | Forecastof Incentive Paymentstobe Updated | Forecast of Incentive Payments Updated | Compensation Administrator |
| MHR-90-20-30 | Compensation Management | Calculation and Communication of Incentive Payments | Incentive Plan Set-Up Completed; Notification Received | Incentive Payments Calculated and Communicated; Employees Informed about Incentive Payment | Compensation Administrator; Compensation Committee; Compensation Planner; Compensation Specialist; Employee; Next Level Compensation Planner |
| MHR-90-30-10 | Compensation Management | Prepare Budgets for LTI Review | New LTI Cycle to be Started | Budget for LTI Approved | Compensation Committee; Compensation Specialist |
| MHR-90-30-20 | Compensation Management | Prepare LTI Review | Budget for LTI Approved | LTI Review Started; Compensation Planners Notified | Compensation Administrator; Compensation Committee; Compensation Specialist |
| MHR-90-30-30 | Compensation Management | Execute LTI Review | LTI Review Started; Compensation Planners Notified | LTI Review Completed; Employees Informed on Outcome of LTI Review | Compensation Administrator; Compensation Committee; Compensation Planner; Compensation Specialist; Next Level Compensation Planner |
| MHR-90-40-10 | Recognition Management | Design and Set-Up Award Programs | Annual Update of Rewards and Recognition Program is Due | Rewards and Recognition Plan Set-Up Completed | Compensation Administrator; Compensation Specialist |
| MHR-90-40-20 | Recognition Management | Nominate and Communicate Award | Need to Nominate a Reward Occurred; Employee Milestone Reached or Live Event Occurred | Reward Nomination Rejected; Employee Informed about Reward Given | Line Manager; Nominator |
| MHR-90-50-10 | Compensation Management | Prepare Cost Plan for Total Compensation Review | New Salary Review Cycle to be Started | Budget for Total Compensation Review Approved | Compensation Committee; Compensation Specialist; Finance and Controlling |
| MHR-90-50-20 | Compensation Management | Prepare Total Compensation Review | Budget for Total Compensation Review Approved | Total Compensation Review Started; Compensation Planners Notified | Compensation Administrator; Compensation Committee; Compensation Specialist |
| MHR-90-50-30 | Compensation Management | Execute Total Compensation Review | Total Compensation Review Started; Notification Received | Total Compensation Review Completed; Employees Informed on Outcome of Total Compensation Review | Compensation Administrator; Compensation Committee; Compensation Planner; Compensation Specialist; Next Level Compensation Planner |

### HR06 Continuous Learning and Mobility

**Learning** (MHR-110), also relevant to HR04. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/learning/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-110-10-20 | Training Management | Analyze Learning Needs | Review of Learning Needs Required | New Content Requirements Approved | Chief Learning Officer; HR Business Partner; Learning Manager |
| MHR-110-10-30 | Training Management | Manage Learning Content | New Content Requirements Approved | Learning Content Updated | Learning Administrator; Learning Manager |
| MHR-110-10-30-10 | Training Management | Decide on Delivery Method | Delivery Method To Be Decided On | Delivery Method Decided | HR Business Partner; Learning Manager |
| MHR-110-10-30-20 | Training Management | Create New Learning Item | New Content Developed or Sourced | Learning Item Created | Learning Administrator |
| MHR-110-10-40 | Training Management | Create Class | Automatic notification when x learners have requested a class to be scheduled; Learning Content Updated | Class Scheduled | Learning Administrator |
| MHR-110-20-10 | Training Management | Assign Learning (Self-Assignment) | Learning Need Identified; Learning Opportunity Identified | No Suitable Learning Found; Learning Assignments Updated | Learner |
| MHR-110-20-20 | Training Management | Assign Learning (Manager Assignment) | Learning Need Identified for Team Member(s) | Learning Assignments Updated | Line Manager |
| MHR-110-20-30 | Training Management | Assign Learning (Mass Assignment) | Learning Need Identified for Group of Learners | Learning Assignments Updated | Learning Administrator |
| MHR-110-20-40 | Training Management | Create External Learner Account (Self-Created) | External Learner Requires an Account | Request Rejected; External Learner Account Created; External Learner Account Created (Not Accessible) | External Learner; Learning Administrator; LMS Service; SAP Identity Provisioning Service; SAP Identity Application Service |
| MHR-110-20-50 | Training Management | Register for Class | Class Scheduled; Learning Assignments Updated | Class requested; Learner Placed on Waitlist; Learner Registered; Registration Cancelled | Learner; Line Manager |
| MHR-110-20-60 | Training Management | Cancel Class Registration | Need to Cancel Registration Identified | Registration Cancelled; Withdrawal Cancelled | Learner; Line Manager |
| MHR-110-20-70 | Training Management | Manage Waitlist | Learner Placed on Waitlist; Registration Cancelled | Learner Registered; Waitlist Management End | Learner |
| MHR-110-20-80 | Training Management | Record Ad Hoc Learning Activities | Ad Hoc Learning Activity Completed | Ad Hoc Learning Activity Discarded; Ad Hoc Learning Activity Recorded | Line Manager |
| MHR-110-20-90 | Training Management | Record Additional Learning Activities | External Activity Completed | Activity Recorded; Request Rejected | Learner; Line Manager |
| MHR-110-20-100 | Training Management | Create Assignment Profile | Automation Need Identified | Assignment Profile Created | Learning Administrator |
| MHR-110-20-110 | Training Management | Execute Assignment Profile | Learner Account Generated; Learner Profile Updated; LMS Process Scheduler | Assignment Profile Executed | Learning Administrator |
| MHR-110-20-120 | Training Management | Personalized Recommendations | LMS Process Scheduler | Learning Recommendations Tile Updated | Learner |
| MHR-110-30-10 | Training Management | Consume Learning (Online Learning) | Learning Assignments Updated; Online Learning Item Due for Completion | Learning Consumed; Rejection Notification Received | Learner; Line Manager |
| MHR-110-30-20 | Training Management | Consume Learning (Class) | Class Started | Learning Consumed | Learner; Learning Instructor |
| MHR-110-30-30 | Training Management | Learning Follow-Up | Learning Consumed | Learning Follow-Up Completed | Learner; Line Manager |

### HR08 Workforce Time and Operations

**Time and Attendance** (MHR-30), also relevant to HR07. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/time-and-attendance/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-30-10-10 | Absence Management | Set Up Time Accounts and Entitlements | Period End Processes to be Scheduled; (Re-) Hiring Event Created in HRIS | Time Accounts and Entitlements Set Up | Time Administrator |
| MHR-30-10-20 | Absence Management | Manage Short Term Absences (Planned) | Need to Take Short Term Leave Occurred; Mandatory Block Leave Was Not Requested; Need to Cancel Leave Request Occurred | Reminder Notification Received; Notification Received; Manage Short Term Absence Completed | Employee; Line Manager; Time Administrator |
| MHR-30-10-30 | Absence Management | Manage Short Term Absences (Unplanned) | Need to Take Short Term Leave Occurred; Need to report Employee Absence Occurred | Notification Received; Manage Short Term Absence Completed | Employee; Line Manager; Time Administrator |
| MHR-30-10-40 | Absence Management | Correct Absence Entitlements | Need for Adjustment of Entitlements Identified | Adjustment Request Denied; Adjustment Request Completed | Employee; Time Administrator |
| MHR-30-10-50 | Absence Management | Pay Out Time Accounts | Pay Out of Time Account Needed; Termination Event Created in HRIS; Period-End Processing Initiated | Notification Received; Payout Entries Created | Employee; Line Manager; Time Administrator |
| MHR-30-10-60 | Absence Management | Purchase Leave | Leave Purchase Required | Purchase Leave Request Approval Received; Additional Leave Purchased | Employee; Line Manager; Time Administrator |
| MHR-30-20-10 | Absence Management | Update Work Schedule Assignment | Need for Different Work Schedule Occurred | Notification Received; Work Schedule Updated | Employee; HR Administrator; Line Manager; Time Administrator |
| MHR-30-20-20 | Absence Management | Create New Work Schedule | Need for New Work Schedule Occurred | Work Schedule Identified | Line Manager; Time Administrator |
| MHR-30-30-10 | Time Sheet Management | Record Working Time | Time Data Entry/Correction Needed | Notification Received; Time Sheet Approved | Employee; Line Manager; Time Administrator |
| MHR-30-30-20 | Time Sheet Management | Record Time Event | Clock-In/Out Entry Needed | Clock-In/Out Entry Recorded | Employee; Line Manager; Time Administrator |

### HR10 Digital Employee Experience

**Employee Experience** (MHR-120), also relevant to HR03. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/employee-experience/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-120-10-10 | Workforce Engagement | Complete Employee Lifecycle Survey | Employee Successfully Onboarded; Employee Offboarded | Survey Submitted | Employee |
| MHR-120-10-20 | Workforce Engagement | Review and Follow Up on Lifecycle Surveys | Periodic Review of Employee Experience Dashboards Needed | Survey Follow-Up Completed | HR Business Partner; Line Manager; Next Level Manager |
| MHR-120-20-10 | HR Case Management | Complete Employee Engagement and Pulse Survey | Employee Engagement Survey and/or Pulse to be Prepared | Survey Submitted | Employee; HR Business Partner |
| MHR-120-20-20 | HR Case Management | Review and Follow Up on Employee Engagement and Pulse Surveys | After Survey Closure | Survey Follow-Up Completed | Employee; HR Business Partner; Line Manager |

**Service Center** (MHR-130), also relevant to HR01. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/service-center/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| MHR-130-10-10 | HR Case Management | Manage Knowledge Base | Needed Knowledge Base Update Identified; Ticket Category Reporting is Executed | Knowledge Base Updated | Knowledge Base Manager; Subject Matter Expert |
| MHR-130-20-10 | HR Case Management | Create Employee Inquiry | Need for HR Assistance Identified | Ticket Created; Issue Resolved | HR Service Rep; Reporter |
| MHR-130-20-20 | HR Case Management | Process Employee Inquiry | Ticket Created; Ticket Updated; Solution Rejected | Ticket Updated; Solution Rejected; Ticket Closed | HR Service Rep; Reporter; Subject Matter Expert |

### HR12 Connected HR Enterprises

**Release Management** (GOV-10), also relevant to HR11. [Open page](https://nbnayak88.github.io/hcm-capability-academy/process-replay/release-management/)

| Code | Process group | Process | Start event | End event | Participants |
|---|---|---|---|---|---|
| GOV-10-10-10 | Group 10 | Review Release Information | New Release Communication | New Release Analyzed | Application Administrator; Change Readiness Network (CRN); System Administrator; Process Owner |
| GOV-10-10-20 | Group 10 | Enable New Release in Preview | New Release is available | New Release Approved | Application Administrator; Change Readiness Network (CRN); Process Owner; System Administrator |
| GOV-10-10-30 | Group 10 | Manage Productive Release | Apply Release1HJune/2HNovember | New Release Deployed | Application Administrator; Change Readiness Network (CRN); Process Owner; System Administrator |
