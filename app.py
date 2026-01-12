import asyncio
from Tool_fn import RealtimeAssistant
import subprocess


#  catching scripts text

catche_txt = {}

if not catche_txt.get("text"):
    with open("instruction.txt", "r") as file:
        script = file.read()
        catche_txt["text"] = script

if not catche_txt.get("text_CMD"):
    with open("script.txt", "r") as file:
        script = file.read()
        catche_txt["text_CMD"] = script


async def LLm_response_Consume(assistant : RealtimeAssistant):
    while True:
        res = await assistant.LLm_res.get()
        print(f"main res : {res}")

async def LLm_response_Consume_CMD(assistant : RealtimeAssistant):
    while True:
        res = await assistant.LLm_res_CMD.get()
        subprocess.run(res,shell=True)
        print(f"main res_CMD : {res}")


async def main():
    loop = asyncio.get_running_loop()
    assistant = RealtimeAssistant(loop)

    orchestrator_task = asyncio.create_task(
        # we wont ues the instriuction script for now
        assistant.llm_orchestrator(
            cmd_script=catche_txt.get("text_CMD"),
            ))
    
    consumer_task_CMD = asyncio.create_task(LLm_response_Consume_CMD(assistant))
    
    try:
        await asyncio.to_thread(assistant.start)
    finally:
        orchestrator_task.cancel()
        assistant.cleanup_audio()
        # consumer_task.cancel()
        consumer_task_CMD.cancel()



if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Exiting...")
