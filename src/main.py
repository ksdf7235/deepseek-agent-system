"""
DeepSeek-R1 Reasoning Agent System using LangGraph
"""
from typing import Annotated, TypedDict
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from langgraph.graph import StateGraph, END
import operator


# AgentState 정의: 메시지 히스토리를 저장
class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], operator.add]


# System Prompt: DeepSeek-R1의 추론 능력을 극대화
SYSTEM_PROMPT = """You are a Reasoning Agent. Before answering, you must output a <think> block to plan your logic step-by-step.

Your response format should be:
<think>
[Your step-by-step reasoning process here]
</think>

[Your final answer here]
"""


def create_agent():
    """LangGraph 에이전트 생성"""
    # ChatOllama 모델 설정 (deepseek-r1:14b)
    llm = ChatOllama(
        model="deepseek-r1:14b",
        base_url="http://localhost:11434",
        temperature=0.7,
    )
    
    # System prompt를 포함한 메시지로 변환
    system_message = HumanMessage(content=SYSTEM_PROMPT)
    
    def reasoning_node(state: AgentState) -> AgentState:
        """추론 및 답변 생성 노드"""
        messages = state["messages"]
        
        # System prompt를 첫 메시지로 추가 (아직 없을 경우)
        if not messages or not isinstance(messages[0], HumanMessage) or SYSTEM_PROMPT not in messages[0].content:
            # System prompt가 포함된 메시지가 없으면 추가
            all_messages = [system_message] + messages
        else:
            all_messages = messages
        
        # LLM 호출
        response = llm.invoke(all_messages)
        
        # 응답을 메시지 히스토리에 추가
        return {"messages": [response]}
    
    # StateGraph 생성
    workflow = StateGraph(AgentState)
    
    # 노드 추가
    workflow.add_node("reasoning", reasoning_node)
    
    # 엣지 설정: 시작 -> 추론 -> 종료
    workflow.set_entry_point("reasoning")
    workflow.add_edge("reasoning", END)
    
    # 그래프 컴파일
    app = workflow.compile()
    
    return app


def main():
    """메인 실행 함수"""
    print("=" * 60)
    print("DeepSeek-R1 Reasoning Agent System")
    print("=" * 60)
    print("\nOllama 서버가 실행 중인지 확인하세요 (http://localhost:11434)")
    print("모델: deepseek-r1:14b\n")
    
    # 에이전트 생성
    agent = create_agent()
    
    # 초기 상태
    initial_state: AgentState = {"messages": []}
    
    print("질문을 입력하세요 (종료하려면 'quit' 또는 'exit' 입력):\n")
    
    while True:
        try:
            # 사용자 입력 받기
            user_input = input("You: ").strip()
            
            if user_input.lower() in ["quit", "exit", "종료"]:
                print("\n에이전트를 종료합니다.")
                break
            
            if not user_input:
                continue
            
            # 사용자 메시지 추가
            user_message = HumanMessage(content=user_input)
            initial_state["messages"].append(user_message)
            
            # 에이전트 실행
            print("\n[에이전트 추론 중...]\n")
            result = agent.invoke(initial_state)
            
            # AI 응답 출력
            if result["messages"]:
                last_message = result["messages"][-1]
                if isinstance(last_message, AIMessage):
                    print(f"Agent: {last_message.content}\n")
                    print("-" * 60 + "\n")
            
            # 상태 업데이트
            initial_state = result
            
        except KeyboardInterrupt:
            print("\n\n에이전트를 종료합니다.")
            break
        except Exception as e:
            print(f"\n오류 발생: {e}\n")
            print("Ollama 서버가 실행 중인지, 모델이 올바르게 로드되었는지 확인하세요.\n")


if __name__ == "__main__":
    main()

