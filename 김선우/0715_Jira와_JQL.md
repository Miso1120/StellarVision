## Jira
- issue tracking 및 프로젝트 관리 툴로, 애자일 개발에서 많이 활용한다.

---

## 애자일 개발 vs 폭포수 개발

### 애자일
- 짧은 주기(스프린트)로 작동하는 반복적 작업  

**장점**  
- 사용자와 지속적으로 소통하며 개발 진행 가능  
- 요구사항의 변경 시 빠른 대응 가능  

**단점**  
- 반복적 작업으로 지루함을 느끼기 쉬움  

### 폭포수
- 요구사항 -> 설계 -> 구현 -> 테스트 -> 배포 순서대로 한 단계씩 작업  
**장점**  
- 일정과 결과를 미리 계획해서 진행 가능  

**단점**  
- 변경이 대처가 어려움  

---

## 스크럼 vs 칸반

- **스크럼**: 정해진 기간 동안 작업을 나눠 반복적으로 진행  
- **칸반**: 정해진 기간 없이 작업을 연속적으로 진행  

---

## DevOps (**Development(개발) + Operations(운영)**)
: 개발팀과 운영팀을 통합하여 협업과 소통 도구를 활용해서 투명성과 신속성을 높이는 것  

**잘 수행하기 위한 조건**  
- 반복적인 작업들을 Tool을 이용해서 자동화  
- 팀원 모두가 알고 있는 하나의 공유된 지표가 필요  
- 장애나 이슈가 있을 때 혼자만 알지 말고 팀원들과 공유 필요  

---

## JQL (Jira Query Language)

- Jira 이슈를 구조적으로 검색하기 위해 제공하는 언어로, SQL과 유사함

### Operators
- `=`, `!=`, `>`, `>=`  
- `in`, `not in`  
- `~` (contains), `!~` (not contains)  
- `is empty`, `is not empty`, `is null`, `is not null`

### Keywords
- `and`, `or`, `not`, `empty`, `null`, `order by`

### Function
- `endOfDay()`, `startOfDay()`  
- `endOfWeek()` → 토요일  
- `startOfWeek()` → 일요일  
- `endOfMonth()`, `startOfMonth()`  
- `endOfYear()`, `startOfYear()`  
- `currentUser()`  
