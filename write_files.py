#!/usr/bin/env python3
"""Write app.js and style.css for BlogSpace website."""

import os

def write_app_js():
    content = r"""// Main Application Module
const app = (() => {
    'use strict';

    const $ = (id) => document.getElementById(id);

    const el = {
        menuToggle: $('menu-toggle'),
        navMenu: $('nav-menu'),
        homeLink: document.querySelector('nav ul li:first-child a'),
        discoverLink: $('discover-link'),
        aboutLink: $('about-link'),
        aboutSection: $('about-section'),
        homeSection: $('home-section'),
        featuredPosts: $('featured-posts'),
        recentPosts: $('recent-posts'),
        postDetail: $('post-detail-section'),
        myPosts: $('my-posts-section'),
        discoverSection: $('discover-section'),
        heroGetStarted: $('hero-get-started'),
        newsletterForm: $('newsletter-form'),
        darkModeToggle: $('dark-mode-toggle'),
        toastContainer: $('toast-container'),
        categoryFilter: $('category-filter'),
        sortBy: $('sort-by'),
        searchPosts: $('search-posts'),
        searchButton: $('search-button'),
        discoverPostsGrid: $('discover-posts-grid'),
        prevPage: $('prev-page'),
        nextPage: $('next-page'),
        currentPageEl: document.querySelector('.current-page'),
        totalPagesEl: $('total-pages'),
    };

    const allSections = [
        el.homeSection, el.featuredPosts, el.recentPosts,
        el.aboutSection, el.postDetail, el.myPosts, el.discoverSection
    ];

    let discoverCurrentPage = 1;
    const POSTS_PER_PAGE = 6;

    const showToast = (message, type = 'info', duration = 3000) => {
        const container = el.toastContainer;
        if (!container) return;
        const toast = document.createElement('div');
        const icons = {
            success: 'fa-check-circle',
            error: 'fa-exclamation-circle',
            info: 'fa-info-circle',
            warning: 'fa-exclamation-triangle',
        };
        toast.className = `toast toast-${type}`;
        toast.innerHTML = `
            <i class="fas ${icons[type] || icons.info}"></i>
            <span>${message}</span>
            <button class="toast-close" aria-label="Dismiss">&times;</button>
        `;
        toast.querySelector('.toast-close').addEventListener('click', () => dismissToast(toast));
        container.appendChild(toast);
        requestAnimationFrame(() => toast.classList.add('toast-visible'));
        toast._timeout = setTimeout(() => dismissToast(toast), duration);
    };

    const dismissToast = (toast) => {
        clearTimeout(toast._timeout);
        toast.classList.remove('toast-visible');
        toast.classList.add('toast-hiding');
        setTimeout(() => toast.remove(), 300);
    };

    window.showToast = showToast;

    const initDarkMode = () => {
        const savedTheme = localStorage.getItem('blogTheme') || 'light';
        applyTheme(savedTheme);
        if (el.darkModeToggle) {
            el.darkModeToggle.addEventListener('click', toggleDarkMode);
        }
    };

    const applyTheme = (theme) => {
        document.documentElement.setAttribute('data-theme', theme);
        const icon = el.darkModeToggle?.querySelector('i');
        if (icon) {
            icon.className = theme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
        }
    };

    const toggleDarkMode = () => {
        const current = document.documentElement.getAttribute('data-theme') || 'light';
        const next = current === 'dark' ? 'light' : 'dark';
        applyTheme(next);
        localStorage.setItem('blogTheme', next);
        showToast(`${next === 'dark' ? 'Dark' : 'Light'} mode activated`, 'info', 2000);
    };

    const hideAllSections = () => {
        allSections.forEach((s) => { if (s) s.style.display = 'none'; });
    };

    const showSection = (sectionName) => {
        hideAllSections();
        switch (sectionName) {
            case 'home':
                if (el.homeSection) el.homeSection.style.display = 'block';
                if (el.featuredPosts) el.featuredPosts.style.display = 'block';
                if (el.recentPosts) el.recentPosts.style.display = 'block';
                break;
            case 'about':
                if (el.aboutSection) el.aboutSection.style.display = 'block';
                break;
            case 'discover':
                if (el.discoverSection) el.discoverSection.style.display = 'block';
                loadDiscoverPosts();
                break;
            case 'post-detail':
                if (el.postDetail) el.postDetail.style.display = 'block';
                break;
            case 'my-posts':
                if (el.myPosts) el.myPosts.style.display = 'block';
                if (typeof postsModule !== 'undefined' && postsModule.showMyPosts) {
                    postsModule.showMyPosts();
                }
                break;
        }
    };

    const setActiveNavLink = (activeLink) => {
        document.querySelectorAll('nav ul li a').forEach((link) => link.classList.remove('active'));
        if (activeLink) activeLink.classList.add('active');
    };

    const loadDiscoverPosts = () => {
        const grid = el.discoverPostsGrid;
        if (!grid) return;
        const category = el.categoryFilter?.value || '';
        const sort = el.sortBy?.value || 'latest';
        const searchQuery = el.searchPosts?.value.trim().toLowerCase() || '';

        grid.innerHTML = '<div class="skeleton-grid">' +
            '<div class="skeleton-card"><div class="skeleton-img"></div><div class="skeleton-line w-60"></div><div class="skeleton-line w-80"></div><div class="skeleton-line w-40"></div></div>'.repeat(3) +
            '</div>';

        setTimeout(() => {
            let allPosts = [];
            if (typeof postsModule !== 'undefined' && postsModule.getAllPosts) {
                allPosts = postsModule.getAllPosts();
            }
            let filtered = [...allPosts];
            if (category) filtered = filtered.filter((p) => p.category === category);
            if (searchQuery) {
                filtered = filtered.filter(
                    (p) => p.title.toLowerCase().includes(searchQuery) ||
                        p.excerpt.toLowerCase().includes(searchQuery) ||
                        p.category.toLowerCase().includes(searchQuery)
                );
            }
            switch (sort) {
                case 'popular':
                    filtered.sort((a, b) => (b.views || 0) - (a.views || 0));
                    break;
                case 'comments':
                    filtered.sort((a, b) => (b.comments?.length || 0) - (a.comments?.length || 0));
                    break;
                default:
                    filtered.sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt));
            }
            const totalPages = Math.max(1, Math.ceil(filtered.length / POSTS_PER_PAGE));
            if (discoverCurrentPage > totalPages) discoverCurrentPage = totalPages;
            const start = (discoverCurrentPage - 1) * POSTS_PER_PAGE;
            const pagePosts = filtered.slice(start, start + POSTS_PER_PAGE);

            if (el.currentPageEl) el.currentPageEl.textContent = discoverCurrentPage.toString();
            if (el.totalPagesEl) el.totalPagesEl.textContent = totalPages.toString();
            if (el.prevPage) el.prevPage.disabled = discoverCurrentPage <= 1;
            if (el.nextPage) el.nextPage.disabled = discoverCurrentPage >= totalPages;

            if (pagePosts.length === 0) {
                grid.innerHTML = '<div class="post-placeholder"><i class="fas fa-search" style="font-size:2rem;margin-bottom:10px;color:var(--text-light);"></i><p>No posts found matching your criteria.</p></div>';
                return;
            }
            grid.innerHTML = '';
            pagePosts.forEach((post) => grid.appendChild(createPostCard(post)));
        }, 300);
    };

    const createPostCard = (post) => {
        const card = document.createElement('div');
        card.className = 'post-card';
        card.setAttribute('data-post-id', post.id);
        const readingTime = calcReadingTime(post.content || post.excerpt || '');
        card.innerHTML = '<div class="post-card-image">' +
            '<img src="' + post.imageUrl + '" alt="' + post.title + '" loading="lazy">' +
            '<span class="post-reading-time"><i class="far fa-clock"></i> ' + readingTime + '</span>' +
            '</div>' +
            '<div class="post-card-content">' +
            '<div class="post-category">' + post.category + '</div>' +
            '<h3 class="post-card-title">' + post.title + '</h3>' +
            '<p class="post-card-excerpt">' + post.excerpt + '</p>' +
            '<div class="post-card-meta">' +
            '<div class="post-author">' +
            '<img src="' + post.author.avatar + '" alt="' + post.author.username + '" loading="lazy">' +
            '<span>' + post.author.username + '</span>' +
            '</div>' +
            '<div class="post-stats">' +
            '<span><i class="far fa-heart"></i> ' + post.likes + '</span>' +
            '<span><i class="far fa-comment"></i> ' + (post.comments?.length || 0) + '</span>' +
            '</div>' +
            '</div>' +
            '</div>';
        card.addEventListener('click', () => {
            if (typeof postsModule !== 'undefined' && postsModule.showPostDetail) {
                postsModule.showPostDetail(post.id);
            }
        });
        return card;
    };

    const calcReadingTime = (content) => {
        const count = content.split(/\s+/).filter(Boolean).length;
        const mins = Math.ceil(count / 200);
        return mins < 1 ? '<1 min read' : mins + ' min read';
    };

    const handleNavClick = (section, link) => {
        return (e) => {
            e.preventDefault();
            showSection(section);
            setActiveNavLink(link);
            if (el.navMenu) el.navMenu.classList.remove('active');
        };
    };

    const init = () => {
        initDarkMode();
        bindEvents();
        showSection('home');
        setActiveNavLink(el.homeLink);
    };

    const bindEvents = () => {
        if (el.menuToggle) {
            el.menuToggle.addEventListener('click', (e) => {
                e.stopPropagation();
                if (el.navMenu) el.navMenu.classList.toggle('active');
            });
        }

        if (el.homeLink) {
            el.homeLink.addEventListener('click', handleNavClick('home', el.homeLink));
        }

        if (el.discoverLink) {
            el.discoverLink.addEventListener('click', handleNavClick('discover', el.discoverLink));
        }

        if (el.aboutLink) {
            el.aboutLink.addEventListener('click', handleNavClick('about', el.aboutLink));
        }

        if (el.heroGetStarted) {
            el.heroGetStarted.addEventListener('click', () => {
                if (typeof auth !== 'undefined' && auth.isLoggedIn && auth.isLoggedIn()) {
                    document.getElementById('create-post-link')?.click();
                } else {
                    document.getElementById('signup-btn')?.click();
                }
            });
        }

        if (el.newsletterForm) {
            el.newsletterForm.addEventListener('submit', (e) => {
                e.preventDefault();
                const input = el.newsletterForm.querySelector('input[type="email"]');
                if (input && input.value.trim()) {
                    showToast('Subscribed to newsletter!', 'success');
                    input.value = '';
                }
            });
        }

        if (el.categoryFilter) {
            el.categoryFilter.addEventListener('change', () => {
                discoverCurrentPage = 1;
                loadDiscoverPosts();
            });
        }

        if (el.sortBy) {
            el.sortBy.addEventListener('change', () => {
                discoverCurrentPage = 1;
                loadDiscoverPosts();
            });
        }

        if (el.searchButton && el.searchPosts) {
            el.searchButton.addEventListener('click', () => {
                discoverCurrentPage = 1;
                loadDiscoverPosts();
            });
            el.searchPosts.addEventListener('keyup', (e) => {
                if (e.key === 'Enter') {
                    discoverCurrentPage = 1;
                    loadDiscoverPosts();
                }
            });
        }

        if (el.prevPage) {
            el.prevPage.addEventListener('click', () => {
                if (discoverCurrentPage > 1) {
                    discoverCurrentPage--;
                    loadDiscoverPosts();
                }
            });
        }

        if (el.nextPage) {
            el.nextPage.addEventListener('click', () => {
                discoverCurrentPage++;
                loadDiscoverPosts();
            });
        }

        document.addEventListener('showHome', () => {
            showSection('home');
            setActiveNavLink(el.homeLink);
        });

        document.addEventListener('showDiscover', () => {
            showSection('discover');
            setActiveNavLink(el.discoverLink);
        });

        document.addEventListener('showMyPosts', () => {
            showSection('my-posts');
        });

        document.addEventListener('showPostDetail', () => {
            showSection('post-detail');
        });

        document.addEventListener('click', (e) => {
            const target = e.target;
            if (el.navMenu && !target.closest('nav') && !target.closest('.mobile-toggle')) {
                el.navMenu.classList.remove('active');
            }
        });
    };

    return { init, showToast };
})();

document.addEventListener('DOMContentLoaded', () => {
    app.init();
});
"""
    with open('js/app.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'app.js written: {len(content)} bytes')


def write_style_css():
    content = """/* ============================================================
   BlogSpace - Main Styles
   ============================================================ */

/* ─── Reset & Base ─────────────────────────────────────────── */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

:root {
    --primary-color: #4a6fa5;
    --primary-dark: #3a5a8a;
    --primary-light: #6b8fc7;
    --secondary-color: #166088;
    --accent-color: #4f9153;
    --accent-light: #6ab86e;
    --text-color: #333333;
    --text-light: #666666;
    --text-muted: #999999;
    --background-color: #ffffff;
    --background-light: #f5f7fa;
    --background-card: #ffffff;
    --border-color: #e1e4e8;
    --danger-color: #e74c3c;
    --success-color: #27ae60;
    --warning-color: #f39c12;
    --info-color: #3498db;
    --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.08);
    --shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
    --shadow-lg: 0 8px 30px rgba(0, 0, 0, 0.12);
    --shadow-hover: 0 6px 20px rgba(0, 0, 0, 0.15);
    --radius-sm: 4px;
    --radius: 8px;
    --radius-lg: 12px;
    --transition: all 0.3s ease;
    --transition-fast: all 0.15s ease;
    --font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    --hero-gradient: linear-gradient(135deg, #4a6fa5 0%, #166088 50%, #1a7a9e 100%);
    --toast-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
    --skeleton-base: #e4e7eb;
    --skeleton-shine: #f0f2f5;
}

/* ─── Dark Mode ─────────────────────────────────────────────── */
[data-theme="dark"] {
    --primary-color: #5a8fc7;
    --primary-dark: #4a7ab5;
    --primary-light: #7aa8d8;
    --secondary-color: #3a8ab8;
    --accent-color: #5ab85e;
    --text-color: #e1e1e1;
    --text-light: #a0a0a0;
    --text-muted: #707070;
    --background-color: #1a1d23;
    --background-light: #22262e;
    --background-card: #282c35;
    --border-color: #3a3f4a;
    --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.3);
    --shadow: 0 2px 10px rgba(0, 0, 0, 0.4);
    --shadow-lg: 0 8px 30px rgba(0, 0, 0, 0.5);
    --shadow-hover: 0 6px 20px rgba(0, 0, 0, 0.5);
    --skeleton-base: #333842;
    --skeleton-shine: #3d424d;
    --hero-gradient: linear-gradient(135deg, #1a2a40 0%, #0d3347 50%, #0f3d4f 100%);
}

body {
    font-family: var(--font-family);
    line-height: 1.6;
    color: var(--text-color);
    background-color: var(--background-light);
    transition: background-color 0.3s ease, color 0.3s ease;
}

.container {
    width: 100%;
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

a {
    text-decoration: none;
    color: var(--primary-color);
    transition: var(--transition);
}

a:hover {
    color: var(--secondary-color);
}

ul {
    list-style: none;
}

/* ─── Typography ─────────────────────────────────────────────── */
h1, h2, h3, h4, h5, h6 {
    margin-bottom: 1rem;
    line-height: 1.3;
    color: var(--text-color);
}

/* ─── Buttons ────────────────────────────────────────────────── */
.btn {
    display: inline-block;
    padding: 0.6rem 1.2rem;
    border-radius: var(--radius-sm);
    font-weight: 500;
    cursor: pointer;
    transition: var(--transition);
    border: none;
    font-size: 0.9rem;
    text-align: center;
}

.btn-primary {
    background-color: var(--primary-color);
    color: white;
}

.btn-primary:hover {
    background-color: var(--primary-dark);
    color: white;
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(74, 111, 165, 0.3);
}

.btn-outline {
    background-color: transparent;
    border: 1px solid var(--primary-color);
    color: var(--primary-color);
}

.btn-outline:hover {
    background-color: var(--primary-color);
    color: white;
}

.btn-large {
    padding: 0.8rem 1.5rem;
    font-size: 1rem;
}

.btn-block {
    display: block;
    width: 100%;
}

.btn-sm {
    padding: 0.4rem 0.8rem;
    font-size: 0.8rem;
}

.btn-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background: none;
    border: 1px solid var(--border-color);
    cursor: pointer;
    color: var(--text-color);
    transition: var(--transition);
    margin-left: 10px;
}

.btn-icon:hover {
    background-color: var(--background-light);
    color: var(--primary-color);
    border-color: var(--primary-color);
}

.btn:disabled {
    opacity: 0.5;
    cursor: not-allowed;
    transform: none !important;
}

/* ─── Header ─────────────────────────────────────────────────── */
header {
    background-color: var(--background-color);
    box-shadow: var(--shadow);
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 1000;
    transition: background-color 0.3s ease;
}

header .container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 20px;
}

.logo h1 {
    font-size: 1.6rem;
    margin: 0;
    color: var(--primary-color);
}

.logo h1 a {
    color: var(--primary-color);
}

.logo h1 a:hover {
    color: var(--primary-dark);
}

nav ul {
    display: flex;
    gap: 5px;
}

nav ul li {
    margin: 0;
}

nav ul li a {
    padding: 8px 14px;
    color: var(--text-color);
    font-weight: 500;
    position: relative;
    border-radius: var(--radius-sm);
    transition: var(--transition);
}

nav ul li a:hover {
    background-color: var(--background-light);
    color: var(--primary-color);
}

nav ul li a::after {
    content: '';
    position: absolute;
    width: 0;
    height: 2px;
    background-color: var(--primary-color);
    bottom: 2px;
    left: 50%;
    transform: translateX(-50%);
    transition: width 0.3s ease;
    border-radius: 1px;
}

nav ul li a:hover::after,
nav ul li a.active::after {
    width: 60%;
}

nav ul li a.active {
    color: var(--primary-color);
    font-weight: 600;
}

.auth-buttons {
    display: flex;
    align-items: center;
    gap: 8px;
}

.user-profile {
    display: flex;
    align-items: center;
}

.user-avatar img {
    width: 35px;
    height: 35px;
    border-radius: 50%;
    object-fit: cover;
    margin-right: 10px;
}

.dropdown {
    position: relative;
}

.dropdown-toggle {
    display: flex;
    align-items: center;
    background: none;
    border: none;
    cursor: pointer;
    font-size: 0.9rem;
    padding: 5px;
    color: var(--text-color);
    gap: 5px;
}

.dropdown-toggle i {
    font-size: 0.7rem;
    transition: transform 0.3s ease;
}

.dropdown:hover .dropdown-toggle i {
    transform: rotate(180deg);
}

.dropdown-menu {
    position: absolute;
    top: 100%;
    right: 0;
    background-color: var(--background-color);
    box-shadow: var(--shadow-lg);
    border-radius: var(--radius);
    width: 200px;
    padding: 8px 0;
    display: none;
    z-index: 100;
    border: 1px solid var(--border-color);
    animation: dropdownFadeIn 0.2s ease;
}

@keyframes dropdownFadeIn {
    from {
        opacity: 0;
        transform: translateY(-8px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.dropdown:hover .dropdown-menu {
    display: block;
}

.dropdown-menu a {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 16px;
    color: var(--text-color);
    font-size: 0.9rem;
    transition: var(--transition-fast);
}

.dropdown-menu a:hover {
    background-color: var(--background-light);
    color: var(--primary-color);
}

.dropdown-divider {
    height: 1px;
    background-color: var(--border-color);
    margin: 4px 0;
}

.mobile-toggle {
    display: none;
}

.mobile-toggle button {
    background: none;
    border: none;
    font-size: 1.4rem;
    color: var(--text-color);
    cursor: pointer;
    padding: 5px;
    transition: var(--transition);
}

.mobile-toggle button:hover {
    color: var(--primary-color);
}

/* ─── Main Content ───────────────────────────────────────────── */
main {
    margin-top: 64px;
    min-height: calc(100vh - 64px - 200px);
}

/* ─── Hero Section ────────────────────────────────────────────── */
.hero {
    background: var(--hero-gradient);
    color: white;
    padding: 100px 0 80px;
    text-align: center;
    position: relative;
    overflow: hidden;
}

.hero::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(255,255,255,0.05) 0%, transparent 70%);
    animation: heroShimmer 15s ease-in-out infinite alternate;
}

@keyframes heroShimmer {
    0% { transform: translate(0, 0); }
    100% { transform: translate(-10%, -10%); }
}

.hero-content {
    position: relative;
    z-index: 1;
}

.hero-content h1 {
    font-size: 2.8rem;
    margin-bottom: 1rem;
    color: white;
    animation: fadeInUp 0.6s ease;
}

.hero-content p {
    font-size: 1.15rem;
    margin-bottom: 2rem;
    max-width: 650px;
    margin-left: auto;
    margin-right: auto;
    opacity: 0.9;
    animation: fadeInUp 0.6s ease 0.1s backwards;
}

.hero-content .btn-large {
    animation: fadeInUp 0.6s ease 0.2s backwards;
}

.hero-content .btn-large:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
}

/* ─── Animations ─────────────────────────────────────────────── */
@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

/* ─── Section Titles ──────────────────────────────────────────── */
.section-title {
    text-align: center;
    margin: 50px 0 35px;
    color: var(--text-color);
    position: relative;
    font-size: 1.8rem;
    font-weight: 700;
}

.section-title::after {
    content: '';
    display: block;
    width: 60px;
    height: 3px;
    background: var(--primary-color);
    border-radius: 2px;
    margin: 12px auto 0;
}

/* ─── Posts Grid ──────────────────────────────────────────────── */
.posts-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
    gap: 28px;
    margin-bottom: 60px;
}

.post-card {
    background-color: var(--background-card);
    border-radius: var(--radius-lg);
    overflow: hidden;
    box-shadow: var(--shadow-sm);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    cursor: pointer;
    border: 1px solid var(--border-color);
}

.post-card:hover {
    transform: translateY(-6px);
    box-shadow: var(--shadow-hover);
}

.post-card-image {
    height: 200px;
    overflow: hidden;
    position: relative;
}

.post-card-image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
}

.post-card:hover .post-card-image img {
    transform: scale(1.08);
}

.post-reading-time {
    position: absolute;
    bottom: 10px;
    right: 10px;
    background: rgba(0, 0, 0, 0.7);
    color: white;
    padding: 4px 10px;
    border-radius: 20px;
    font-size: 0.75rem;
    backdrop-filter: blur(4px);
}

.post-card-content {
    padding: 20px;
}

.post-category {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    background-color: rgba(74, 111, 165, 0.1);
    color: var(--primary-color);
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: capitalize;
    margin-bottom: 10px;
    letter-spacing: 0.3px;
}

.post-card-title {
    font-size: 1.2rem;
    margin-bottom: 10px;
    line-height: 1.4;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.post-card-excerpt {
    color: var(--text-light);
    font-size: 0.9rem;
    margin-bottom: 16px;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
    line-height: 1.5;
}

.post-card-meta {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 0.82rem;
    color: var(--text-light);
    border-top: 1px solid var(--border-color);
    padding-top: 14px;
}

.post-author {
    display: flex;
    align-items: center;
    gap: 8px;
}

.post-author img {
    width: 28px;
    height: 28px;
    border-radius: 50%;
    object-fit: cover;
}

.post-stats {
    display: flex;
    gap: 14px;
}

.post-stats span {
    display: flex;
    align-items: center;
    gap: 4px;
}

.post-stats i {
    font-size: 0.8rem;
}

/* ─── Posts List ──────────────────────────────────────────────── */
.posts-list {
    margin-bottom: 60px;
}

.post-list-item {
    display: flex;
    margin-bottom: 24px;
    background-color: var(--background-card);
    border-radius: var(--radius-lg);
    overflow: hidden;
    box-shadow: var(--shadow-sm);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    cursor: pointer;
    border: 1px solid var(--border-color);
}

.post-list-item:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow-hover);
}

.post-list-image {
    flex: 0 0 220px;
    height: 160px;
    overflow: hidden;
    position: relative;
}

.post-list-image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
}

.post-list-item:hover .post-list-image img {
    transform: scale(1.06);
}

.post-list-content {
    flex: 1;
    padding: 22px;
}

.post-list-title {
    font-size: 1.25rem;
    margin-bottom: 8px;
}

.post-list-excerpt {
    color: var(--text-light);
    font-size: 0.9rem;
    margin-bottom: 12px;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.post-actions {
    display: flex;
    gap: 8px;
}

.post-actions .btn-sm {
    font-size: 0.78rem;
}

/* ─── Post Detail ─────────────────────────────────────────────── */
.post-detail {
    background-color: var(--background-card);
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-sm);
    margin-bottom: 60px;
    padding: 40px;
    border: 1px solid var(--border-color);
}

.post-navigation {
    margin-bottom: 20px;
}

.post-navigation .btn {
    display: inline-flex;
    align-items: center;
    gap: 8px;
}

.post-header {
    margin-bottom: 30px;
}

.post-title {
    font-size: 2.2rem;
    margin-bottom: 16px;
    line-height: 1.3;
}

.post-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
    margin-bottom: 20px;
    color: var(--text-light);
    font-size: 0.9rem;
}

.post-meta > div {
    display: flex;
    align-items: center;
    gap: 6px;
}

.post-meta i {
    font-size: 0.85rem;
}

.post-author-info {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 30px;
    padding: 16px 20px;
    background-color: var(--background-light);
    border-radius: var(--radius);
}

.post-author-avatar {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    overflow: hidden;
    flex-shrink: 0;
}

.post-author-avatar img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.post-author-name {
    font-weight: 600;
    font-size: 1rem;
}

.post-featured-image {
    width: 100%;
    max-height: 450px;
    margin-bottom: 35px;
    border-radius: var(--radius);
    overflow: hidden;
}

.post-featured-image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.post-content {
    line-height: 1.9;
    margin-bottom: 40px;
    font-size: 1.05rem;
}

.post-content p {
    margin-bottom: 20px;
}

.post-actions-detail {
    display: flex;
    align-items: center;
    gap: 20px;
    padding: 20px 0;
    border-top: 1px solid var(--border-color);
    border-bottom: 1px solid var(--border-color);
    margin-bottom: 30px;
}

.post-actions-detail button {
    display: flex;
    align-items: center;
    gap: 8px;
    background: none;
    border: 1px solid var(--border-color);
    padding: 8px 16px;
    border-radius: 20px;
    cursor: pointer;
    color: var(--text-light);
    transition: var(--transition);
    font-size: 0.9rem;
}

.post-actions-detail button:hover {
    border-color: var(--primary-color);
    color: var(--primary-color);
    background-color: rgba(74, 111, 165, 0.05);
}

.post-actions-detail button.liked {
    color: var(--danger-color);
    border-color: var(--danger-color);
    background-color: rgba(231, 76, 60, 0.05);
}

.post-stats-detail {
    margin-left: auto;
    color: var(--text-light);
    font-size: 0.9rem;
}

/* ─── Comments ───────────────────────────────────────────────── */
.post-comments h3 {
    margin-bottom: 24px;
    font-size: 1.3rem;
}

.comment-form {
    margin-bottom: 35px;
}

.comment-input-container {
    display: flex;
    gap: 12px;
    margin-bottom: 12px;
}

.comment-avatar {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    object-fit: cover;
    flex-shrink: 0;
}

.comment-input-container textarea {
    flex: 1;
    padding: 12px 16px;
    border: 1px solid var(--border-color);
    border-radius: var(--radius);
    resize: vertical;
    min-height: 80px;
    font-family: inherit;
    font-size: 0.95rem;
    transition: border-color 0.3s ease;
    background-color: var(--background-color);
    color: var(--text-color);
}

.comment-input-container textarea:focus {
    outline: none;
    border-color: var(--primary-color);
    box-shadow: 0 0 0 3px rgba(74, 111, 165, 0.15);
}

.comment-form button {
    float: right;
}

.comments-list {
    margin-top: 10px;
}

.no-comments {
    text-align: center;
    padding: 30px;
    color: var(--text-light);
    background-color: var(--background-light);
    border-radius: var(--radius);
}

.comment {
    display: flex;
    gap: 16px;
    margin-bottom: 24px;
    padding-bottom: 24px;
    border-bottom: 1px solid var(--border-color);
}

.comment:last-child {
    border-bottom: none;
    margin-bottom: 0;
    padding-bottom: 0;
}

.comment-avatar {
    flex: 0 0 44px;
}

.comment-avatar img {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    object-fit: cover;
}

.comment-content {
    flex: 1;
}

.comment-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
}

.comment-author {
    font-weight: 600;
    font-size: 0.95rem;
}

.comment-date {
    color: var(--text-muted);
    font-size: 0.8rem;
}

.comment-text {
    margin-bottom: 10px;
    line-height: 1.6;
    font-size: 0.95rem;
}

.comment-actions button {
    background: none;
    border: none;
    cursor: pointer;
    color: var(--text-light);
    font-size: 0.85rem;
    display: flex;
    align-items: center;
    gap: 5px;
    padding: 4px 8px;
    border-radius: 15px;
    transition: var(--transition-fast);
}

.comment-actions button:hover {
    color: var(--primary-color);
    background-color: rgba(74, 111, 165, 0.05);
}

.comment-actions button.liked {
    color: var(--danger-color);
}

/* ─── Forms ───────────────────────────────────────────────────── */
.form-group {
    margin-bottom: 20px;
}

.form-group label {
    display: block;
    margin-bottom: 6px;
    font-weight: 500;
    font-size: 0.9rem;
}

.form-group input,
.form-group select,
.form-group textarea {
    width: 100%;
    padding: 10px 14px;
    border: 1px solid var(--border-color);
    border-radius: var(--radius-sm);
    font-size: 0.95rem;
    transition: border-color 0.3s ease, box-shadow 0.3s ease;
    font-family: inherit;
    background-color: var(--background-color);
    color: var(--text-color);
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
    outline: none;
    border-color: var(--primary-color);
    box-shadow: 0 0 0 3px rgba(74, 111, 165, 0.15);
}

/* ─── Modals ──────────────────────────────────────────────────── */
.modal {
    display: none;
    position: fixed;
    z-index: 2000;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(0, 0, 0, 0.5);
    align-items: center;
    justify-content: center;
    backdrop-filter: blur(2px);
}

.modal-content {
    background-color: var(--background-card);
    padding: 32px;
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-lg);
    width: 90%;
    max-width: 500px;
    position: relative;
    animation: modalFadeIn 0.3s ease;
    max-height: 90vh;
    overflow-y: auto;
}

.wide-modal {
    max-width: 700px;
}

@keyframes modalFadeIn {
    from {
        opacity: 0;
        transform: translateY(-30px) scale(0.97);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

.close {
    position: absolute;
    top: 16px;
    right: 20px;
    font-size: 1.6rem;
    cursor: pointer;
    color: var(--text-light);
    transition: var(--transition);
    line-height: 1;
}

.close:hover {
    color: var(--danger-color);
    transform: rotate(90deg);
}

/* ─── Utilities ───────────────────────────────────────────────── */
.text-center {
    text-align: center;
}

/* ─── About Section ────────────────────────────────────────────── */
.about-content {
    background-color: var(--background-card);
    padding: 35px;
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-sm);
    margin-bottom: 60px;
    border: 1px solid var(--border-color);
}

.about-content p {
    margin-bottom: 16px;
    font-size: 1.05rem;
    line-height: 1.7;
}

.about-content h3 {
    margin-top: 30px;
    margin-bottom: 15px;
    color: var(--primary-color);
}

.about-content ul {
    padding-left: 24px;
    margin-bottom: 20px;
}

.about-content ul li {
    margin-bottom: 10px;
    list-style-type: disc;
    line-height: 1.6;
}

/* ─── Footer ──────────────────────────────────────────────────── */
footer {
    background-color: #1a1d23;
    color: #c0c4cc;
    padding: 60px 0 20px;
}

.footer-content {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 40px;
    margin-bottom: 40px;
}

.footer-logo h3 {
    color: white;
    margin-bottom: 10px;
    font-size: 1.4rem;
}

.footer-logo p {
    color: #90949c;
    font-size: 0.9rem;
}

.footer-links h4,
.footer-social h4,
.footer-newsletter h4 {
    color: white;
    margin-bottom: 16px;
    font-size: 1rem;
}

.footer-links ul li {
    margin-bottom: 10px;
}

.footer-links ul li a {
    color: #90949c;
    font-size: 0.9rem;
    transition: var(--transition);
}

.footer-links ul li a:hover {
    color: white;
    padding-left: 4px;
}

.social-icons {
    display: flex;
    gap: 10px;
}

.social-icons a {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 38px;
    height: 38px;
    background-color: rgba(255, 255, 255, 0.08);
    color: #c0c4cc;
    border-radius: 50%;
    transition: var(--transition);
    font-size: 1rem;
}

.social-icons a:hover {
    background-color: var(--primary-color);
    color: white;
    transform: translateY(-3px);
}

.footer-newsletter p {
    margin-bottom: 14px;
    color: #90949c;
    font-size: 0.9rem;
}

.footer-newsletter form {
    display: flex;
}

.footer-newsletter input {
    flex: 1;
    padding: 10px 14px;
    border: none;
    border-radius: var(--radius-sm) 0 0 var(--radius-sm);
    background-color: rgba(255, 255, 255, 0.1);
    color: white;
    font-size: 0.9rem;
}

.footer-newsletter input::placeholder {
    color: #707070;
}

.footer-newsletter button {
    border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
}

.footer-bottom {
    text-align: center;
    padding-top: 24px;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    color: #707070;
    font-size: 0.85rem;
}

/* ─── Placeholders ────────────────────────────────────────────── */
.post-placeholder,
.featured-post-placeholder {
    background-color: var(--background-card);
    border-radius: var(--radius-lg);
    padding: 40px 20px;
    text-align: center;
    color: var(--text-light);
    box-shadow: var(--shadow-sm);
    border: 1px solid var(--border-color);
    grid-column: 1 / -1;
}

/* ─── Messages ────────────────────────────────────────────────── */
.message {
    padding: 12px 16px;
    border-radius: var(--radius-sm);
    margin-bottom: 20px;
    font-size: 0.9rem;
}

.error-message {
    background-color: rgba(231, 76, 60, 0.1);
    color: var(--danger-color);
    border: 1px solid rgba(231, 76, 60, 0.2);
}

.success-message {
    background-color: rgba(39, 174, 96, 0.1);
    color: var(--success-color);
    border: 1px solid rgba(39, 174, 96, 0.2);
}

/* ─── Discover Section ────────────────────────────────────────── */
.discover-filters {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
    margin-bottom: 35px;
    background-color: var(--background-card);
    padding: 24px;
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-sm);
    border: 1px solid var(--border-color);
    align-items: end;
}

.filter-group {
    flex: 1;
    min-width: 180px;
}

.filter-group label {
    display: block;
    margin-bottom: 6px;
    font-weight: 500;
    font-size: 0.85rem;
    color: var(--text-light);
}

.filter-group select {
    width: 100%;
    padding: 10px 14px;
    border: 1px solid var(--border-color);
    border-radius: var(--radius-sm);
    font-size: 0.9rem;
    background-color: var(--background-color);
    color: var(--text-color);
    cursor: pointer;
}

.filter-group select:focus {
    outline: none;
    border-color: var(--primary-color);
}

.search-box {
    flex: 2;
    min-width: 260px;
    display: flex;
}

.search-box input {
    flex: 1;
    padding: 10px 14px;
    border: 1px solid var(--border-color);
    border-right: none;
    border-radius: var(--radius-sm) 0 0 var(--radius-sm);
    font-size: 0.9rem;
    background-color: var(--background-color);
    color: var(--text-color);
}

.search-box input:focus {
    outline: none;
    border-color: var(--primary-color);
}

.search-box button {
    border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
}

.pagination {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 20px;
    margin: 40px 0;
}

#page-numbers {
    font-size: 0.9rem;
    color: var(--text-light);
}

.current-page {
    font-weight: 700;
    color: var(--primary-color);
    font-size: 1.1rem;
}

/* ─── Toast Notifications ─────────────────────────────────────── */
#toast-container {
    position: fixed;
    bottom: 24px;
    right: 24px;
    z-index: 9999;
    display: flex;
    flex-direction: column;
    gap: 10px;
    pointer-events: none;
}

.toast {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 14px 18px;
    border-radius: var(--radius);
    color: white;
    font-size: 0.9rem;
    box-shadow: var(--toast-shadow);
    transform: translateX(120%);
    transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.35s ease;
    opacity: 0;
    min-width: 300px;
    max-width: 420px;
    pointer-events: auto;
    position: relative;
}

.toast-visible {
    transform: translateX(0);
    opacity: 1;
}

.toast-hiding {
    transform: translateX(120%);
    opacity: 0;
}

.toast-success {
    background-color: var(--success-color);
}

.toast-error {
    background-color: var(--danger-color);
}

.toast-info {
    background-color: var(--info-color);
}

.toast-warning {
    background-color: var(--warning-color);
}

.toast i {
    font-size: 1.2rem;
    flex-shrink: 0;
}

.toast span {
    flex: 1;
}

.toast-close {
    background: none;
    border: none;
    color: rgba(255, 255, 255, 0.8);
    font-size: 1.3rem;
    cursor: pointer;
    padding: 0 2px;
    line-height: 1;
    transition: color 0.2s ease;
}

.toast-close:hover {
    color: white;
}

/* ─── Skeleton Loading ────────────────────────────────────────── */
.skeleton-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
    gap: 28px;
    width: 100%;
}

.skeleton-card {
    background-color: var(--background-card);
    border-radius: var(--radius-lg);
    overflow: hidden;
    border: 1px solid var(--border-color);
}

.skeleton-img {
    height: 200px;
    background: linear-gradient(90deg, var(--skeleton-base) 25%, var(--skeleton-shine) 50%, var(--skeleton-base) 75%);
    background-size: 200% 100%;
    animation: shimmer 1.5s ease-in-out infinite;
}

.skeleton-line {
    height: 14px;
    margin: 16px 20px;
    background: linear-gradient(90deg, var(--skeleton-base) 25%, var(--skeleton-shine) 50%, var(--skeleton-base) 75%);
    background-size: 200% 100%;
    animation: shimmer 1.5s ease-in-out infinite;
    border-radius: 4px;
}

.skeleton-line.w-60 { width: 60%; }
.skeleton-line.w-80 { width: 80%; }
.skeleton-line.w-40 { width: 40%; }

@keyframes shimmer {
    0% { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}

/* ─── Page Transitions ────────────────────────────────────────── */
section {
    animation: fadeIn 0.35s ease;
}
"""
    with open('css/style.css', 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'style.css written: {len(content)} bytes')


if __name__ == '__main__':
    write_app_js()
    write_style_css()
    print('Done!')
