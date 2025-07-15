## Spring Data JPA Repository 핵심 요약
```java
public interface UserRepository extends JpaRepository<User, Long> {
    // 커스텀 쿼리 메서드 추가 가능
}
// JpaRepository<엔티티타입, PK타입> 상속 시 다양한 기본 메서드 사용 가능

---

### 기본 제공 메서드

| 메서드            | 설명                 | 예시                             |
|-------------------|----------------------|----------------------------------|
| save(entity)      | 저장/수정            | userRepository.save(user)        |
| findById(id)      | PK로 단건 조회       | userRepository.findById(1L)      |
| findAll()         | 전체 조회            | userRepository.findAll()         |
| deleteById(id)    | PK로 삭제            | userRepository.deleteById(1L)    |
| delete(entity)    | 엔티티로 삭제        | userRepository.delete(user)      |
| count()           | 전체 개수 조회       | userRepository.count()           |
| existsById(id)    | PK 존재 여부 확인    | userRepository.existsById(1L)    |

---

### 메서드 명명 규칙

메서드 이름만으로 SQL 쿼리를 자동 생성!

패턴  
[조회수식어] + By + [엔티티필드][연산자][연결어][엔티티필드][연산자] ... [OrderBy정렬필드정렬방향]  
- 조회수식어: find, read, get 등(보통 findBy)
- 필드명: Entity 클래스의 변수명 사용
- 연산자/연결어: 아래 정리

---

### 자주 쓰는 명명 키워드

| 키워드            | 의미           | Repository 메서드 예시                            | 생성되는 SQL 예시                                                    |
|-------------------|---------------|---------------------------------------------------|-----------------------------------------------------------------------|
| And               | 그리고(동시 조건)   | `findByEmailAndUsername(String e, String u)`      | `SELECT * FROM user WHERE email = ? AND username = ?`                |
| Or                | 또는(하나라도)     | `findByEmailOrUsername(String e, String u)`       | `SELECT * FROM user WHERE email = ? OR username = ?`                 |
| Containing        | 포함(Like %값%) | `findByNameContaining(String name)`               | `SELECT * FROM user WHERE name LIKE %?%`                             |
| In                | 여러 값 포함(IN)  | `findByStatusIn(List<String> statuses)`           | `SELECT * FROM user WHERE status IN (?, ?, ...)`                     |
| GreaterThan       | 크다(초과, >)    | `findByAgeGreaterThan(int age)`                   | `SELECT * FROM user WHERE age > ?`                                   |
| LessThan          | 작다(미만, <)    | `findByScoreLessThan(int score)`                  | `SELECT * FROM user WHERE score < ?`                                 |
| OrderBy           | 정렬           | `findByStatusOrderByCreatedAtDesc(String s)`      | `SELECT * FROM user WHERE status = ? ORDER BY created_at DESC`        |
| IsNull/NotNull    | Null 체크      | `findByDeletedAtIsNull()`                         | `SELECT * FROM user WHERE deleted_at IS NULL`                        |
| Between           | 사이(범위)       | `findByAgeBetween(int min, int max)`              | `SELECT * FROM user WHERE age BETWEEN ? AND ?`                       |


---