import asyncio

from gui_agent_loop_core.util.gui_agent_stream_wrapper import (
    test_async_gui_agent_stream_wrapper as run_async_gui_agent_stream_wrapper_check,
    test_sync_gui_agent_stream_wrapper as run_sync_gui_agent_stream_wrapper_check,
)


def test_async_gui_agent_stream_wrapper_run():
    asyncio.run(run_async_gui_agent_stream_wrapper_check())


def test_sync_gui_agent_stream_wrapper_run():
    run_sync_gui_agent_stream_wrapper_check()
