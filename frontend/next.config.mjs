/** Every page is written to ./out as a plain HTML file (static export), so nginx can serve the site as files. */
const nextConfig = {
  output: 'export',
  trailingSlash: true,          // /courses/ -> out/courses/index.html, the same addresses the site has always used
  images: { unoptimized: true },
  reactStrictMode: true,
};

export default nextConfig;
