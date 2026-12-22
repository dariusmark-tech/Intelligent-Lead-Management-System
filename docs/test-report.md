\# Intelligent Lead Management System — Test Report



\## 1. Testing Overview



The Intelligent Lead Management System was tested using synthetic lead records and a custom FastAPI scoring service.



The objective was to verify data validation, normalization, duplicate detection, API integration, retry handling, lead classification, failure logging, notifications, and workflow error handling.



\## 2. Test Environment



| Component | Configuration |

|---|---|

| Workflow platform | n8n Cloud |

| Scoring API | Python + FastAPI |

| Lead storage | Google Sheets |

| Notifications | Discord |

| API tunneling | Cloudflare Tunnel |

| Test environment | Windows + PowerShell |

| Dataset | 100 synthetic lead records |



\## 3. Dataset Design



The generated dataset contains 100 records:



| Record Type | Designed Count |

|---|---:|

| Valid records before deduplication | 90 |

| Invalid records | 10 |

| Duplicate records within batch | 10 |

| Total records | 100 |



The dataset also includes alternate field names, inconsistent formatting, and designated scoring-failure test records.



\## 4. Component Test Results



| Test | Expected Behavior | Actual Result |

|---|---|---|

| Webhook authentication | Reject invalid credentials | Verified during troubleshooting |

| Lead intake | Accept valid JSON batch | Verified |

| Validation | Identify invalid records | 90 valid, 10 invalid |

| Normalization | Standardize incoming fields | Verified |

| Batch deduplication | Identify duplicate emails | Designed for 10 duplicates |

| Country enrichment | Retrieve region information | Tested |

| Scoring API | Return numeric lead score | Tested |

| API failure handling | Preserve failed records | Verified |

| Google Sheets logging | Store failed records | Verified |

| Discord summary | Display actual execution counts | Verified |

| Central error workflow | Notify on unexpected failures | Verified |



\## 5. Full Batch Test Results



\*\*Status: Pending final 100-record end-to-end execution.\*\*



| Metric | Expected | Actual |

|---|---:|---:|

| Received | 100 | Pending |

| Invalid | 10 | Pending |

| Batch duplicates | 10 | Pending |

| New unique valid leads | 80 | Pending |

| Successfully scored | Depends on API responses | Pending |

| Scoring failures | Depends on API responses | Pending |

| Saved leads | Depends on scoring results | Pending |



\## 6. Reliability and Error Handling



The scoring API simulates temporary service failures, rate limiting, and permanent failures.



The main workflow uses retry handling for scoring requests. Failed records remain part of the processing flow and are logged in the Rejected sheet.



The central error workflow was tested using an unexpected workflow failure. It successfully generated Discord error notifications containing the failed node and execution URL.



\## 7. Observed Issues and Resolutions



| Issue | Resolution |

|---|---|

| Webhook authentication failure | Corrected the Header Auth credential |

| Cloudflare hostname resolution failure | Updated the scoring API endpoint |

| Empty Google Sheets Values to Send | Configured failed-record field mapping |

| Discord displayed raw expressions | Corrected Expression mode |

| Error details displayed as object text | Improved error serialization |



\## 8. Final Validation



The individual workflow components have been tested.



The complete 100-record test and reconciliation check remain pending. Final actual counts should be recorded after a complete end-to-end execution.



\## 9. Conclusion



The project demonstrates an automated lead management architecture with structured data processing, API integration, retry handling, duplicate detection, centralized error reporting, and operational notifications.



The final validation will establish whether all incoming records are accounted for without silent data loss.
