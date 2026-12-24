# Demo script: Video Publishing Workflow

Video: [watch the video](https://sreechakra180.github.io/project-videos/n8n-video-workflow/) (3:10, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Four minutes, ready or not | This video workflow orders a clip, waits exactly four minutes, and moves on. If the clip takes five, the next step finds nothing. |
| 0:09 | One video, every day | A short video every day sounds easy. But it means an idea, clips, sound, a final cut, and many uploads. |
| 0:18 | One video, every day | This workflow does all of it with ready made steps, and without a person. |
| 0:23 | What it can do | These are the main features. 35 connected steps. Idea, clips, sound and final cut. |
| 0:32 | What it can do | Also: upload steps for nine sites. Check without n8n. |
| 0:38 | Architecture | A schedule starts it once a day. |
| 0:41 | Architecture | A model writes the idea and the prompts. Other services make the clips and the sound. |
| 0:47 | Architecture | A table keeps track, and one service uploads to all platforms. |
| 0:52 | One run, step by step | Here is one run, step by step. Start once a day. Create an idea and prompts. Make clips and sound. |
| 1:01 | One run, step by step | Then: merge the video. Upload it. |
| 1:06 | Is the file complete? | I could not run it, because it needs five paid accounts. So I checked the file itself. |
| 1:12 | Is the file complete? | Thirty five steps, thirty four links, and no broken one. |
| 1:17 | The way of one video | Here is the main path. First the idea, which is saved in a table. |
| 1:23 | The way of one video | Then each scene becomes a clip, and each clip gets a sound. |
| 1:28 | The way of one video | At the end, the clips are joined, and the video goes to the platforms. |
| 1:33 | How I check the links | The check collects every link, and compares both ends with the list of steps. |
| 1:38 | How I check the links | One wrong name would stop the whole chain, and you would notice it only at night. |
| 1:43 | Two weak points | After it orders a clip, it waits exactly four minutes. If the clip needs five, the next step finds nothing. |
| 1:51 | Two weak points | Better: ask every twenty seconds if it is ready, and stop after ten minutes. |
| 1:57 | Two weak points | And no step tries again after an error. One short network problem, and the day is lost. |
| 2:04 | Design choices | Why is it built this way? A sheet keeps the state between steps. |
| 2:09 | Design choices | Another choice: one upload service instead of nine. |
| 2:14 | Size and tools | It is built with n8n, GPT-4.1, Wavespeed AI, Fal AI and Blotato. |
| 2:21 | Size and tools | In total, it has about 19 lines of code in 4 files. There are no automated tests yet. |
| 2:28 | What a reviewer should know | It publishes without a person looking at it. Add one step for approval, for example a message with two buttons. |
| 2:36 | What a reviewer should know | Every run costs money at several services. Put a limit on each account. |
| 2:42 | What a reviewer should know | It looks like a public template that was adapted. Say so, if you show it. |
| 2:48 | What a reviewer should know | There is a check for the file, but there was no test with the real services. |
| 2:53 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:59 | Run it yourself | Its status today: walkthrough, file checked, workflow not run. |
| 3:04 | Closing card | Next: approval by a person, then a first real run with one platform. |

<!-- detailed-video:end -->
