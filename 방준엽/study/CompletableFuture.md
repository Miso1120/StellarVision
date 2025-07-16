### CompletableFuture

**비동기작업 실행**

```java
List<CompletableFuture<List<Document>>> futures = regions.stream()
                .map(region -> CompletableFuture.supplyAsync(
                                () -> kakaoMapService.searchPlacesByKeyword(region, CategoryGroupCode.AT4,
                                        DEFAULT_PAGE, DEFAULT_SIZE), kakaoTaskExecutor)
                        .orTimeout(2, TimeUnit.SECONDS)
                        .exceptionally(ex -> {
                            throw new RuntimeException("[ERROR] 장소를 가져오는데 에러가 발생했습니다.");
                        }))
                .toList();
```

- `supplyAsync`의 사용
    - `supplyAsync`는 비동기 작업의 결과를 받아올 수 있다.
    - 원하는 쓰레드풀을 사용하려면 ExecutorService를 파라미터로 넘겨주면 된다.
- 반환값 `CompletableFuture`
    - 조금 뒤에 생산해 줄 비동기 작업이라 생각하면 된다.
    - 만들어진 여러 비동기 작업들을 한 곳에 담아 둔 컨테이너

https://docs.oracle.com/javase/8/docs/api/java/util/concurrent/CompletableFuture.html#supplyAsync-java.util.function.Supplier-

```java
CompletableFuture<Void> allDone = CompletableFuture.allOf(
                futures.toArray(new CompletableFuture[0]));
```

- allDone이 담고 있는 의미
    - 전달한 모든 Future가 완료될 때 **정상완료**의 의미를 가짐(모니터링 변수)

```java
List<Document> documents = allDone.thenApply(v -> futures.stream()
                        .map(CompletableFuture::join)
                        .flatMap(List::stream)
                        .distinct()
                        .toList())
                .join(); // 실제 결과 꺼내기
```

- `thenApply`
    - allDone이 완료된 직후 호출할 콜백을 등록