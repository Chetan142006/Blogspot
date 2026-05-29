// Main Application Module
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
        const readingTime = typeof postsModule !== 'undefined' && postsModule.calcReadingTime
            ? postsModule.calcReadingTime(post.content || post.excerpt || '')
            : '<1 min read';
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
