# fal.ai

## Key

The scripts read the key from `FAL_KEY`, or from the file that `FAL_KEY_FILE` names. Each shell command starts a new shell, so the file is the practical way.

- If the user's shell already has `FAL_KEY`, use that and make no file.
- If the user gives the key in the conversation, write it to `<scratch>/fal.key` (a file that holds only the key, mode 600, outside the project) and set `FAL_KEY_FILE` on each command. Delete the file in the report step.
- The key appears in one place only: that file. Keep it out of project files, the page, prompts, command output and replies.

## Models

Use the models that the user names. If they name none:

| Job | Endpoint | Fields that matter |
|---|---|---|
| First frame | `google/nano-banana-3/edit` | `prompt`, `image_urls` (list), `aspect_ratio`, `resolution`, `output_format`, `num_images` → `images[0].url` |
| Transition | `bytedance/seedance-2.5/image-to-video` | `prompt`, `image_url`, `resolution` (`720p`), `duration` (`'5'`), `generate_audio` (false), `return_last_frame` (true), `codec` (`H264`) → `video.url`, `last_frame.url`, `seed` |

The transition model must hold a character and a style steady, and must return its last frame. If it cannot return the last frame, take the last JPEG from `extract_frames.swift` as the next seed.

Endpoint names and fields change. Before the first call to an endpoint, read its live schema, and change the request body in `first_frame.py` or `clip.py` if a field differs:

```bash
curl -s "https://fal.ai/api/models?keywords=seedance"
```

```bash
curl -s "https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=bytedance/seedance-2.5/image-to-video"
```

## Price

```bash
curl -s -H "Authorization: Key $(cat "$FAL_KEY_FILE")" "https://api.fal.ai/v1/models/pricing?endpoint_id=bytedance/seedance-2.5/image-to-video&endpoint_id=google/nano-banana-3/edit"
```

Estimate = one image + (states − 1) clips at the clip duration, plus 40% for retakes. In the worked example, 5 transitions needed 7 clips. The estimate is yours; the true cost is on the user's fal.ai dashboard, so say that in the report.

## Queue API

`scripts/fal.py` does this: `POST https://queue.fal.run/<endpoint>` with the JSON body and the header `Authorization: Key <key>`; poll the returned `status_url` until `COMPLETED`; `GET` the returned `response_url`. Local images go in the body as base64 data URIs. If a call times out locally, the request can still complete: poll its `status_url` again before you submit a new one, or you pay twice.
