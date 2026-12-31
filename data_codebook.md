# [Novartis - Breast Cancer Progression Prediction](https://www.kaggle.com/competitions/novartis-breastcancer)
## **Dataset Codebook**

## Provided Dataset Overview
Raw data are provided as CSV files for the train (`train.csv` and files enclosed in `/train/*`) dataset as well as dummy data for for the test set with a similar layout.
- Primary table is `train.csv` or `test.csv` with `USUBJID` as the primary key.
- The two study settings that carry equal weight for determining score are encoded in the `STUDYTYPE` variable, in the primary tables.  The train dataset only
  includes patients from the observational registry setting (`STUDYTYPE` == 2).
- Additional tables (organized by train or test set) include Vital Signs (`VS.csv`), Eastern Cooperative Oncology Group (ECOG) performance. 
  status assessments (`ECOG.csv`), Electrocardiographic (ECG) assessments (`ECG.csv`), Longitudinal general cancer quality-of-life scores (`QS1.csv`), Longitudinal breast-cancer-specific quality-of-life scores (`QS2.csv`), Prior medication regimens (`PriorMED.csv`), Prior Radiation Regimens (`PriorRAD.csv`), and Prior Surgery (`PriorSUR.csv`).
- Patients are clinically diagnosed with advanced breast cancer per the competition description.  This description itself is open to nuance 
  and in its simplest form may simply be described as breast cancer that has spread to other compartments/locations.  `STAGEINIT` and `STAGEBSL` may be useful to understand more formal staging.
- Based on the description, it seems likely that all patients are on treatment with ribociclib, although this needs to be diligenced.

## Variables and Descriptions By File
|File        |Variable   |Description |
|------------|-----------|------------|
|`train.csv`, `test.csv`|STUDYTYPE | 1 = interventional trial, 2 = observational registry (always 2 in train.csv).|
|`train.csv`, `test.csv`|ETHNIC | race/ethnicity (1 = Caucasian, 2 = Black, 3 = Asian, 97 = Unknown, 98 = Other).|
|`train.csv`, `test.csv`|MENOSTAT | baseline menopausal status (1 = pre-/perimenopausal, 2 = postmenopausal).|
|`train.csv`, `test.csv`|AGEGROUP | baseline age bracket (1 = <50, 2 = 50–<60, 3 = 60–<70, 4 = 70–<80, 5 = >=80 years).|
|`train.csv`, `test.csv`|STAGEINIT, STAGEBSL | AJCC breast cancer stage at initial diagnosis and Baseline (0 = Stage 0, 1 = IA, 2 = IB, 3 = IIA, 4 = IIB, 5 = IIIA, 6 = IIIB, 7 = IIIC, 8 = IV).|
|`train.csv`, `test.csv`|STAGEINITDAY | day of initial diagnosis staging.|
|`train.csv`, `test.csv`|META, LOC | baseline metastatic and locally advanced disease indicators.|
|`train.csv`, `test.csv`|METALOC[1-6] | metastatic involvement across 6 masked anatomical sites.|
|`train.csv`, `test.csv`|RECSTATUS[1-3] | masked tumor receptor statuses (0 = Negative, 1 = Positive).|
|`train.csv`, `test.csv`|HISTGRAD | histological tumor grade (1 = well differentiated, 2 = moderately differentiated, 3 = poorly differentiated, 4 = undifferentiated, 99 = Unknown).|
|`train.csv`, `test.csv`|AEACNRIB | masked Ribociclib adverse-event dose action (1, 2, or blank if none recorded).|
|`train.csv`, `test.csv`|SAECOUNT, SAESOC_[1-17], SAEHLG_[1-41] | observation-window Serious Adverse Event (SAE) total and masked MedDRA System Organ Class (SOC) / High Level Group (HLG) counts (HLG indices 13 and 22 absent). SOC/HLG columns are blank when a patient has no retained coded SAEs, including a small subset with SAECOUNT > 0 whose SAEs fell under rare MedDRA terms pruned during de-identification.
|`train.csv`, `test.csv`|CTCCOUNT, CTCSOC_[1-17], CTCHLG_[1-25] | observation-window CTCAE Grade >= 3 adverse event total and masked MedDRA SOC / HLG counts (SOC/HLG blank when CTCCOUNT == 0).|
|`train.csv`, `test.csv`|MHCOUNT, MHSOC_[1-24], MHHLG_[1-72] | baseline medical history total and masked MedDRA SOC / HLG counts (SOC/HLG blank when MHCOUNT == 0).
|`train.csv`, `test.csv`|CMCOUNT, CMATC_[1-70] | observation-window concomitant medication total and masked WHO Anatomical Therapeutic Chemical (ATC) counts (index 65 absent).|
|`train.csv`, `test.csv`|THERAPY[1-5] | baseline antineoplastic combination therapies: THERAPY1 = SERD (Fulvestrant), THERAPY2 = non-steroidal aromatase inhibitor (Anastrozole/Letrozole), THERAPY3 = steroidal aromatase inhibitor (Exemestane), THERAPY4 = chemotherapy, THERAPY5 = GnRH analogue (Goserelin).|
|`train.csv`, `test.csv`|PROGRESS | target event indicator (1 = documented disease progression, 0 = right-censored without documented progression). train.csv only.|
|`train.csv`|PROGRESSDAY | target days from Baseline to progression or censoring (> 99). train.csv only.|
|`/[train or test]/VS.csv`|TESTDAY | assessment day.|
|`/[train or test]/VS.csv`|HRTRATE | sitting heart rate (bpm).|
|`/[train or test]/VS.csv`|DIABP | diastolic blood pressure (mmHg).|
|`/[train or test]/VS.csv`|SYSBP | systolic blood pressure (mmHg).|
|`/[train or test]/VS.csv`|WEIGHT | body weight (kg).|
|`/[train or test]/VS.csv`|HEIGHT | body height (cm).|
|`/[train or test]/ECOG.csv`|ECOGDAY | assessment day.|
|`/[train or test]/QS1csv`|QSDAY | questionnaire completion day.|
|`/[train or test]/QS1csv`|SCORE[1-3] | SCORE1 = global health / quality of life (higher is better), SCORE2 = functional summary (higher is better), SCORE3 = symptom burden (higher = more symptoms).|
|`/[train or test]/QS2csv`|QSDAY |questionnaire completion day.|
|`/[train or test]/QS2csv`|SCORE[4-5] | SCORE4 = breast-cancer symptom summary (higher = more symptoms), SCORE5 = disease-specific functional summary (higher is better).|
|`/[train or test]/ECOG.csv`|ECOG | performance grade (0 = fully active through 4 = completely disabled).|
|`/[train or test]/PriorMED.csv`|PTMEDNAM | masked prior systemic drug class (1–6)|
|`/[train or test]/PriorMED.csv`|PTMEDSTARTDAY, PTMEDENDDAY | regimen start and end days (PTMEDENDDAY, PTMEDBRESP, and PTMEDREAS are masked to blank when PTMEDENDDAY > 99)|
|`/[train or test]/PriorMED.csv`|PTMEDSET | clinical setting (1 = adjuvant, 2 = neoadjuvant, 3 = other)|
|`/[train or test]/PriorMED.csv`|PTMEDBRESP | best tumor response (1 = Complete Response, 2 = Partial Response, 3 = Stable Disease, 4 = Progressive Disease).|
|`/[train or test]/PriorMED.csv`|PTMEDREAS | discontinuation reason (1 = progression-induced, 2 = non-progression-induced).|
|`/[train or test]/PriorRAD.csv`|RADIOSTARTDAY, RADIOENDDAY | radiotherapy start and end days.|
|`/[train or test]/PriorRAD.csv`|RADIOSET | clinical setting (1 = adjuvant, 2 = neoadjuvant, 3 = other).|
|`/[train or test]/PriorRAD.csv`|RADIOLOC | irradiated anatomical site (1 = Lymph nodes, 2 = Breast, 3 = Brain, 4 = Thorax, 5 = Abdomen, 6 = Other).|
|`/[train or test]/PriorSUR.csv`|SURGERYDAY | surgery day.|
|`/[train or test]/PriorSUR.csv`|SURGERYRESIDIS | post-surgical residual disease status (0 = No, 1 = Yes, 98 = Not applicable, 99 = Unknown).|