# Manual Test Cases

## Main Menu

| Test | Expected Result |
|--------|----------------|
| Valid option | Correct feature opens |
| Invalid option | Error message displayed |
| Negative number | Error message |
| Decimal input | Validation message |
| Text input | Validation message |

---

## Employee Search

| Test | Expected Result |
|--------|----------------|
| Existing ID | Employee displayed |
| Non-existing ID | Not found message |
| Negative ID | Not found message |
| Text input | Validation message |

---

## Department Search

| Test | Expected Result |
|--------|----------------|
| Existing department | Employees displayed |
| Different capitalization | Employees displayed |
| Leading/trailing spaces | Employees displayed |
| Empty input | Validation message |
| Non-existing department | No employees found |

---

## Salary Range Search

| Test | Expected Result |
|--------|----------------|
| Valid range | Matching employees |
| Minimum > Maximum | Automatically corrected |
| Equal values | Exact salary match |
| Negative values | No employees found |
| Very high values | No employees found |

---

## Experience Search

| Test | Expected Result |
|--------|----------------|
| Zero years | All employees |
| Exact match | Matching employees |
| High value | No employees found |
| Negative value | Validation message |

---

## Salary Increment

| Test | Expected Result |
|--------|----------------|
| 10% increment | Preview then update |
| 0% | Validation message |
| Negative percentage | Validation message |
| 100% | Salary doubles |
| Cancel operation | No changes saved |

---

## File Handling

| Test | Expected Result |
|--------|----------------|
| Missing JSON file | Empty database loaded |
| Corrupted JSON | Empty database loaded |
| Save changes | JSON updated successfully |