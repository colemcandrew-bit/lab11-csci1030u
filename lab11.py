# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
    #   ...
    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    async def _double_one(n):
        await asyncio.sleep(0)
        return n * 2

    coros = [_double_one(n) for n in numbers]
    results = await asyncio.gather(*coros)
    return list(results)


async def fastest(jobs):
    # Outline:
    #   ...
    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)
    if not jobs:
        return None

    async def _run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    tasks = [asyncio.create_task(_run_job(label, delay)) for label, delay in jobs]
    winner = None
    try:
        for completed in asyncio.as_completed(tasks):
            winner = await completed
            break
    finally:
        for task in tasks:
            if not task.done():
                task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)

    return winner


def echo_once(host, port, message):
    # Outline:
    #   ...
    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))
        sock.sendall(message.encode())
        data = sock.recv(1024)
        return data.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    print(asyncio.run(gather_doubled([1, 2, 3, 4])))
    print(asyncio.run(fastest([("A", 0.06), ("B", 0.02), ("C", 0.04)])))


if __name__ == "__main__":
    main()
