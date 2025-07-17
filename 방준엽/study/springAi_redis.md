### 개인 사이드 프로젝트에서 있었던 트러블 슈팅 내용.
---


# 에러 정의

어떤 에러를 맞닥뜨렸나요?

---

`Could not read JSON: Cannot construct instance of org.springframework.ai.chat.messages.UserMessage (although at least one Creator exists): cannot deserialize from Object value (no delegate- or property-based Creator)`

→ 들어온 JSON 형태를 인스턴스화 시도하다가 에러발생

`org.springframework.ai.chat.messages.UserMessage` 

- Spring ai에서 지원해주는 객체로 역직렬화를 할 수 없다

# 에러 원인

에러의 원인이 무엇이었나요?

---

Spring Ai 1.0.0 에 대한 정보글이 많이 없어 힘들었다..

공식문서를 잘 이해하는 법을 연습해야 한다

**redis 저장을 어떻게 하는가**

```java
    @Override
    public void saveAll(String conversationId, List<Message> messages) {
        String key = KEY_PREDIX + conversationId;
        deleteByConversationId(key);

        BoundListOperations<String, Object> ops = redisTemplate.boundListOps(key);
        for (Message m : messages) {
            ops.rightPush(m);
        }
        redisTemplate.expire(key, TTL);
    }
```

- spring ai에서 제공해주는 `ChatMemoryRepository`를 상속받아 Redis로 재정의 하였다
- Message 객체를 저장하고 있음을 확인할 수 있다

그렇다면 이번엔 `Message` 객체가 어떻게 생겼는지 확인해보자!

```java
public interface Message extends Content {
    MessageType getMessageType();
}
```

참 간단하게 생겼다 이 `Message` 인터페이스를 구현하는 구현체 5가지가 있다.

그 중 `UserMessage` 라는 녀석도 있다 이녀석을 살펴보자

**UserMessage**

```java
//
// Source code recreated from a .class file by IntelliJ IDEA
// (powered by FernFlower decompiler)
//

package org.springframework.ai.chat.messages;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collection;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import org.springframework.ai.content.Media;
import org.springframework.ai.content.MediaContent;
import org.springframework.core.io.Resource;
import org.springframework.lang.NonNull;
import org.springframework.lang.Nullable;
import org.springframework.util.Assert;
import org.springframework.util.StringUtils;

public class UserMessage extends AbstractMessage implements MediaContent {
    protected final List<Media> media;

    public UserMessage(String textContent) {
        this(textContent, new ArrayList(), Map.of());
    }

    private UserMessage(String textContent, Collection<Media> media, Map<String, Object> metadata) {
        super(MessageType.USER, textContent, metadata);
        Assert.notNull(media, "media cannot be null");
        Assert.noNullElements(media, "media cannot have null elements");
        this.media = new ArrayList(media);
    }

    public UserMessage(Resource resource) {
        this(MessageUtils.readResource(resource));
    }

    public String toString() {
        String var10000 = this.getText();
        return "UserMessage{content='" + var10000 + "', properties=" + String.valueOf(this.metadata) + ", messageType=" + String.valueOf(this.messageType) + "}";
    }

    @NonNull
    public String getText() {
        return this.textContent;
    }

    public List<Media> getMedia() {
        return this.media;
    }

    public UserMessage copy() {
        return (new Builder()).text(this.getText()).media(List.copyOf(this.getMedia())).metadata(Map.copyOf(this.getMetadata())).build();
    }

    public Builder mutate() {
        return (new Builder()).text(this.getText()).media(List.copyOf(this.getMedia())).metadata(Map.copyOf(this.getMetadata()));
    }

    public static Builder builder() {
        return new Builder();
    }

    public static class Builder {
        @Nullable
        private String textContent;
        @Nullable
        private Resource resource;
        private List<Media> media = new ArrayList();
        private Map<String, Object> metadata = new HashMap();

        public Builder() {
        }

        public Builder text(String textContent) {
            this.textContent = textContent;
            return this;
        }

        public Builder text(Resource resource) {
            this.resource = resource;
            return this;
        }

        public Builder media(List<Media> media) {
            this.media = media;
            return this;
        }

        public Builder media(@Nullable Media... media) {
            if (media != null) {
                this.media = Arrays.asList(media);
            }

            return this;
        }

        public Builder metadata(Map<String, Object> metadata) {
            this.metadata = metadata;
            return this;
        }

        public UserMessage build() {
            if (StringUtils.hasText(this.textContent) && this.resource != null) {
                throw new IllegalArgumentException("textContent and resource cannot be set at the same time");
            } else {
                if (this.resource != null) {
                    this.textContent = MessageUtils.readResource(this.resource);
                }

                return new UserMessage(this.textContent, this.media, this.metadata);
            }
        }
    }
}
```

`UserMessage` 는 사용자의 메세지를 나타낸다.

즉 우리가 Message를 저장할 때 `UserMessage`객체를 사용하여 사용자의 메세지를 저장한다.

메세지를 직렬화 역직렬화 할 때 사용하는 `ObjectMapper`를 봐보자

**RedisConfig**

```java
        ObjectMapper objectMapper = new ObjectMapper()
                .registerModule(new ParameterNamesModule()) // 생성자 기반 DTO
                .registerModule(new Jdk8Module())           // Optional 타입 필드
                .registerModule(new JavaTimeModule());      // java.time
```

`RedisConfig`의 코드 블럭이다.

직렬화 할 때 `@class` 메타데이터를 붙여 역직렬화 할 때 참고하도록 한다.

- ex) `"@class":"com.ssafy.ai.dto.MessageInfoDTO”`

자 이제 다시 에러로 돌아와보자

우리는 `Message`객체를 redis에 넣고 있었고 redis에 저장될 때 `@class` 정보가 붙어있다.


`UserMessage` 객체를 보면 알겠지만 역직렬화가 불가능한 객체이다!!

이러한 이유들로 에러가 발생하였다.

# 에러 해결

에러를 어떻게 해결하셨나요?

---

그렇다면 직렬화를 할 수 있게 우리의 DTO로 한번 거쳐주는 작업이 필요하다 

코드와 함께 확인하자

**Method : saveAll**

```java
		@Override
    public void saveAll(String conversationId, List<Message> messages) {
        String key = KEY_PREDIX + conversationId;
        deleteByConversationId(key);

        List<MessageInfoDTO> meesageInfoList = messages.stream()
                .map(m -> {
                    AIRole role = AIRole.valueOf(m.getMessageType()
                            .name());
                    String content = m.getText();
                    Long timestamp = Instant.now()
                            .toEpochMilli();

                    return new MessageInfoDTO(role, content, timestamp);
                })
                .toList();

        BoundListOperations<String, Object> ops = redisTemplate.boundListOps(key);
        for (MessageInfoDTO messageInfoDTO : meesageInfoList) {
            ops.rightPush(messageInfoDTO);
        }
        redisTemplate.expire(key, TTL);
    }
```

MessageInfoDTO를 사용하여 redis에 MessageInfoDTO를 직렬화 하여 담아두었다.

**Method : findByConversationId**

```java
		@Override
    public List<Message> findByConversationId(String conversationId) {
        String key = KEY_PREDIX + conversationId;
        List<Object> range = redisTemplate.opsForList()
                .range(key, 0, -1);

        return range.stream()
                .map(o -> (MessageInfoDTO) o)
                .map(dto -> {
                    // 반환 타입을 Message
                    Message msg;
                    if (dto.getRole() == AIRole.USER) {
                        msg = new UserMessage(dto.getContent());
                    } else {
                        msg = new AssistantMessage(dto.getContent());
                    }
                    return msg;
                })
                .toList();
    }
```

역직렬화를 할 때 먼저 Object 객체를 MessageInfo 객체로 형변환 시켜준다.

spring ai가 제공해주는 객체에 맞게 값만 꺼내어 넣어준다.