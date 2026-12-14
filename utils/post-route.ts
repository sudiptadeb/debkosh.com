// Where a blog post is served: content/blog/<slug>.md has the content path
// /blog/<slug> and its page is /blogs/<slug>. Used by the blog pages and the
// RSS feed.
export function postRoute(post: any) {
  return `/blogs/${post._path.split('/').pop()}`
}
