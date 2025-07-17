# Jenkins 관련 학습내용

## 개요
Jenkins는 자바 기반의 오픈소스로, 자바 프로젝트에 최적화 되어있다.

---

## Jenkins의 특징 및 장점

- **자바 기반**
  - Jenkins는 Java로 개발되어 있어 자바 프로젝트와의 호환성이 뛰어남
  - 다양한 운영체제(Windows, 리눅스 등)에서 동작

- **애자일 개발에 적합**
  - 반복적 개발·빨라진 릴리즈에 맞는 자동화된 빌드/테스트/배포 지원
  - 빠른 피드백과 지속적 개선 가능

- **워크플로우 제어**
  - 파이프라인 기능과 Job 조합을 통한 복잡한 빌드·배포 워크플로우 설계 가능
  - 조건, 분기, 병렬 처리 등 세부적인 흐름 제어 지원

- **다양한 플러그인 연동**
  - 수백 개 이상의 플러그인을 통해 Git, Maven, Docker, 테스트, 배포 등과 손쉽게 연동 가능
  - 외부 도구·서비스와의 통합도 쉽게 확장 가능

- **top 5 ci/cd 도구**

| 항목                  | Jenkins                        | CircleCI             | TeamCity                    | Bamboo                        | GitLab                        |
|-----------------------|-------------------------------|----------------------|-----------------------------|-------------------------------|-------------------------------|
| 오픈소스              | 예                            | 아니오               | 아니오                      | 아니오                        | 아니오                        |
| 사용 편의성 및 셋업   | 중간                          | 중간                 | 중간                        | 중간                          | 중간                          |
| 내장 기능             | 3/5                           | 4/5                  | 4/5                         | 4/5                           | 4/5                           |
| 통합성                | ★★★★★                         | ★★★★                | ★★★★                        | ★★★★                          | ★★★★★                         |
| 호스팅                | 온프레미스 & 클라우드          | 온프레미스 & 클라우드| 온프레미스                  | 온프레미스 & Bitbucket Cloud  | 온프레미스 & 클라우드          |
| 무료 버전             | 예                            | 예                   | 예                          | 예                            | 예                            |
| 에이전트 라이선스 가격| 무료                          | 월 $39~              | $299부터(일회성 결제)        | $10부터(일회성 결제)           | 월 $4/유저당                  |
| 지원 OS               | Windows, Linux, macOS, Unix   | Linux 또는 macOS     | Windows, Linux, macOS, Solaris, FreeBSD 등 | Windows, Linux, macOS, Solaris | Ubuntu, Debian, CentOS, Oracle Linux |



**젠킨스에서 git과 maven 설정

- git 설정

global tool configuration -> git 항목 ->Path to Git executable: 젠킨스가 설치된 pc에 git 커맨드를 사용할 수 있는지 확인하고 git 입력

젠킨스 관리->플러그인-> Github 검색, Github plugin 설치 확인

플러그인 maven integration 검색해서 설치 후 global tool configuration에서 git 때와 같이 설정해줌 


- maven 프로젝트 생성

jenkins에서 pom 관련 이점을 가지고있다.
소스코드 관리는 git


- IaC (Infrastructure as Code)

**ansible
- 여러 개의 서버를 효율적으로 관리할 수 있게 해 주는 환경 구성 자동화 도구
- push 기반 서비스. simple, agentless

**구성도
- Ansible-server ->Ansible-node01/Ansible-node02/Ansible-node03 (병렬)

 
**Install Ansible
- 리눅스에서 설치, 도커 인스턴스에 설치
**Run Ansible Server

- 멱등성: 같은 설정을 여러 번 적용하더라도 결과가 달라지지 않는 성질
**Test Ansible module
