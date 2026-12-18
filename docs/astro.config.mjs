// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightLinksValidator from 'starlight-links-validator';
import rehypeAstroRelativeMarkdownLinks from 'astro-rehype-relative-markdown-links';
import { unified } from '@astrojs/markdown-remark';

export default defineConfig({
	site: 'https://grimoirelab.org',
	trailingSlash: 'always',
	markdown: {
		processor: unified({
			// Pages link to each other with relative links to Markdown files
			// (e.g. `[Install](../install/index.md)`), so links also work when
			// browsing the files on GitHub. This plugin turns them into site URLs.
			rehypePlugins: [
				[rehypeAstroRelativeMarkdownLinks, { collectionBase: false, trailingSlash: 'always' }],
			],
		}),
	},
	integrations: [
		starlight({
			title: 'GrimoireLab',
			description:
				'GrimoireLab is an open source data platform for analytics and insights about software development processes.',
			logo: { src: './src/assets/grimoirelab-logo.svg' },
			favicon: '/favicon.svg',
			customCss: [
				'@fontsource-variable/inter',
				'@fontsource-variable/jetbrains-mono',
				'./src/styles/theme.css',
			],
			social: [{ icon: 'github', label: 'GitHub', href: 'https://github.com/chaoss/grimoirelab' }],
			editLink: { baseUrl: 'https://github.com/chaoss/grimoirelab/edit/2.x/docs/' },
			components: {
				ThemeSelect: './src/components/ThemeSelect.astro',
			},
			plugins: [starlightLinksValidator()],
			sidebar: [
				{
					label: 'Developers',
					items: [{ label: 'Writing documentation', slug: 'develop/writing-docs' }],
				},
			],
		}),
	],
});
