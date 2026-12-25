---
id: cb2c85d604
question: 'Why does the media agent fail with `ModelOverloadedError: status_code:
  529` when `view_image` attaches a full-size image?'
sort_order: 9
---

If `view_image` returns the full-resolution image as `image/png`, the media agent may hit a service-side overload and fail with `ModelOverloadedError` (HTTP 529), even while text-only requests succeed.

A practical workaround is to resize the image before attaching it back to the tool call result. For example, in `view_image`, load the file, downscale it (e.g., `img.thumbnail((512, 512))`), write the resized image to an in-memory buffer, and return that smaller PNG in the `BinaryContent`.

This approach matches the observed behavior in Lesson 2.2: the full ~1024×1024 Sana PNG (~1.2 MB) reliably triggered 529, while a 512px copy (~260 KB) returned 200.

Note: the exact size limit wasn’t confirmed, so if you still see 529, downscale further and/or reduce the image dimensions before returning it.