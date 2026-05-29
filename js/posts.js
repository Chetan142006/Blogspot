// Posts Module
const postsModule = (() => {
    let posts = JSON.parse(localStorage.getItem('blogPosts')) || generateSamplePosts();

    const featuredPostsGrid = document.getElementById('featured-posts-grid');
    const recentPostsList = document.getElementById('recent-posts-list');
    const createPostLink = document.getElementById('create-post-link');
    const createPostModal = document.getElementById('create-post-modal');
    const closeCreatePost = document.getElementById('close-create-post');
    const createPostForm = document.getElementById('create-post-form');
    const postDetailSection = document.getElementById('post-detail-section');
    const postDetailContent = document.getElementById('post-detail-content');
    const backToPostsBtn = document.getElementById('back-to-posts');
    const commentsList = document.getElementById('comments-list');
    const commentFormContainer = document.getElementById('comment-form-container');
    const myPostsSection = document.getElementById('my-posts-section');
    const myPostsList = document.getElementById('my-posts-list');
    const myPostsLink = document.getElementById('my-posts-link');

    const init = () => {
        if (!localStorage.getItem('blogPosts')) {
            localStorage.setItem('blogPosts', JSON.stringify(posts));
        }
        bindEvents();
        displayFeaturedPosts();
        displayRecentPosts();
    };

    const bindEvents = () => {
        if (createPostLink) {
            createPostLink.addEventListener('click', (e) => {
                e.preventDefault();
                if (!auth.isLoggedIn()) {
                    if (window.showToast) window.showToast('Please log in to create a post', 'warning');
                    return;
                }
                createPostModal.style.display = 'flex';
            });
        }

        if (closeCreatePost) {
            closeCreatePost.addEventListener('click', () => {
                createPostModal.style.display = 'none';
                createPostForm.reset();
                const sb = createPostForm.querySelector('button[type="submit"]');
                if (sb) sb.textContent = 'Publish Post';
                delete createPostForm.dataset.editing;
                delete createPostForm.dataset.editingId;
            });
        }

        if (createPostForm) {
            createPostForm.addEventListener('submit', handleCreatePost);
        }

        if (backToPostsBtn) {
            backToPostsBtn.addEventListener('click', () => {
                document.dispatchEvent(new CustomEvent('showHome'));
            });
        }

        if (myPostsLink) {
            myPostsLink.addEventListener('click', (e) => {
                e.preventDefault();
                document.dispatchEvent(new CustomEvent('showMyPosts'));
            });
        }

        document.addEventListener('userLoggedIn', () => {
            displayFeaturedPosts();
            displayRecentPosts();
        });

        document.addEventListener('userLoggedOut', () => {
            if (myPostsSection) myPostsSection.style.display = 'none';
            document.dispatchEvent(new CustomEvent('showHome'));
            displayFeaturedPosts();
            displayRecentPosts();
        });

        window.addEventListener('click', (e) => {
            if (e.target === createPostModal) {
                createPostModal.style.display = 'none';
                createPostForm.reset();
                const sb = createPostForm.querySelector('button[type="submit"]');
                if (sb) sb.textContent = 'Publish Post';
                delete createPostForm.dataset.editing;
                delete createPostForm.dataset.editingId;
            }
        });
    };

    function generateSamplePosts() {
        return [
            {
                id: '1',
                title: 'Getting Started with Web Development',
                content: 'Web development is an exciting field that combines creativity with technical skills.\n\nHTML provides the structure of a webpage. CSS is used for styling and layout. JavaScript adds interactivity.\n\nTo get started you will need a text editor and a web browser.',
                excerpt: 'Learn the basics of HTML, CSS, and JavaScript to kickstart your web development journey.',
                category: 'technology',
                author: { id: 'admin1', username: 'TechGuru', avatar: 'https://randomuser.me/api/portraits/men/32.jpg' },
                createdAt: '2025-02-15T14:22:00Z',
                updatedAt: null,
                imageUrl: 'https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=600',
                comments: [
                    { id: 'c1', author: { id: 'user1', username: 'CodeNewbie', avatar: 'https://randomuser.me/api/portraits/women/44.jpg' }, content: 'This is exactly what I needed! Thanks.', createdAt: '2025-02-16T09:30:00Z', likes: 5 }
                ],
                likes: 24, views: 152, featured: true
            },
            {
                id: '2',
                title: 'The Art of Travel Photography',
                content: 'Travel photography is about capturing the essence of a place through its landscapes and culture.\n\nKeep your camera accessible and charged. Golden hour offers the best natural light.\n\nLook for unique details and everyday scenes that capture authentic character.',
                excerpt: 'Improve your travel photography skills with these practical tips and creative approaches.',
                category: 'travel',
                author: { id: 'admin2', username: 'WorldExplorer', avatar: 'https://randomuser.me/api/portraits/women/68.jpg' },
                createdAt: '2025-02-10T10:15:00Z',
                updatedAt: null,
                imageUrl: 'https://images.unsplash.com/photo-1500835556837-99ac94a94552?w=600',
                comments: [],
                likes: 37, views: 215, featured: true
            },
            {
                id: '3',
                title: 'Healthy Eating on a Budget',
                content: 'Eating healthy does not have to break the bank.\n\nPlan your meals weekly and make a shopping list. Buy seasonal fruits and vegetables.\n\nBuy grains and beans in bulk. Cook from scratch rather than buying processed foods.',
                excerpt: 'Discover practical strategies for eating nutritious meals without spending a fortune.',
                category: 'food',
                author: { id: 'admin3', username: 'NutritionPro', avatar: 'https://randomuser.me/api/portraits/men/45.jpg' },
                createdAt: '2025-02-05T16:40:00Z',
                updatedAt: null,
                imageUrl: 'https://images.unsplash.com/photo-1490818387583-1baba5e638af?w=600',
                comments: [
                    { id: 'c2', author: { id: 'user2', username: 'BudgetChef', avatar: 'https://randomuser.me/api/portraits/women/22.jpg' }, content: 'Great tips! Check farmers markets near closing time.', createdAt: '2025-02-06T14:20:00Z', likes: 8 },
                    { id: 'c3', author: { id: 'user3', username: 'HealthyStudent', avatar: 'https://randomuser.me/api/portraits/men/67.jpg' }, content: 'As a college student, this is really helpful.', createdAt: '2025-02-08T19:15:00Z', likes: 3 }
                ],
                likes: 42, views: 310, featured: false
            },
            {
                id: '4',
                title: 'Mindfulness Practices for Busy People',
                content: 'In todays fast-paced world, even brief mindful moments can reduce stress.\n\nStart with micro-practices: three conscious breaths before checking your phone.\n\nTry the 3-3-3 technique when overwhelmed: name three things you see, hear, and move.',
                excerpt: 'Incorporate mindfulness into your busy schedule with these simple techniques.',
                category: 'health',
                author: { id: 'admin4', username: 'MindfulLiving', avatar: 'https://randomuser.me/api/portraits/women/95.jpg' },
                createdAt: '2025-01-28T08:50:00Z',
                updatedAt: null,
                imageUrl: 'https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=600',
                comments: [],
                likes: 56, views: 423, featured: true
            },
            {
                id: '5',
                title: 'Understanding Cryptocurrency Basics',
                content: 'Cryptocurrency is digital currency using cryptography for security on blockchain networks.\n\nBitcoin was the first cryptocurrency. Ethereum introduced smart contracts.\n\nThe blockchain is a distributed ledger recording all transactions across a network.',
                excerpt: 'Learn the fundamental concepts of cryptocurrency and blockchain technology.',
                category: 'technology',
                author: { id: 'admin1', username: 'TechGuru', avatar: 'https://randomuser.me/api/portraits/men/32.jpg' },
                createdAt: '2025-01-20T11:30:00Z',
                updatedAt: null,
                imageUrl: 'https://images.unsplash.com/photo-1621761191319-c6fb62004040?w=600',
                comments: [
                    { id: 'c4', author: { id: 'user4', username: 'CryptoEnthusiast', avatar: 'https://randomuser.me/api/portraits/men/28.jpg' }, content: 'Great overview! Also worth mentioning proof of work vs proof of stake.', createdAt: '2025-01-21T16:45:00Z', likes: 12 }
                ],
                likes: 29, views: 275, featured: false
            }
        ];
    }

    const calcReadingTime = (content) => {
        const count = content.split(/\s+/).filter(Boolean).length;
        const mins = Math.ceil(count / 200);
        return mins < 1 ? '<1 min read' : mins + ' min read';
    };

    const displayFeaturedPosts = () => {
        if (!featuredPostsGrid) return;
        const fp = posts.filter(p => p.featured);
        if (fp.length === 0) {
            featuredPostsGrid.innerHTML = '<div class="featured-post-placeholder"><p>No featured posts yet.</p></div>';
            return;
        }
        let html = '';
        fp.forEach(post => {
            html += `<div class="post-card" data-post-id="${post.id}">
                <div class="post-card-image">
                    <img src="${post.imageUrl}" alt="${post.title}" loading="lazy">
                    <span class="post-reading-time"><i class="far fa-clock"></i> ${calcReadingTime(post.content || '')}</span>
                </div>
                <div class="post-card-content">
                    <div class="post-category">${post.category}</div>
                    <h3 class="post-card-title">${post.title}</h3>
                    <p class="post-card-excerpt">${post.excerpt}</p>
                    <div class="post-card-meta">
                        <div class="post-author">
                            <img src="${post.author.avatar}" alt="${post.author.username}" loading="lazy">
                            <span>${post.author.username}</span>
                        </div>
                        <div class="post-stats">
                            <span><i class="far fa-heart"></i> ${post.likes}</span>
                            <span><i class="far fa-comment"></i> ${post.comments.length}</span>
                        </div>
                    </div>
                </div>
            </div>`;
        });
        featuredPostsGrid.innerHTML = html;
        featuredPostsGrid.querySelectorAll('.post-card').forEach(c => {
            c.addEventListener('click', () => showPostDetail(c.dataset.postId));
        });
    };

    const displayRecentPosts = () => {
        if (!recentPostsList) return;
        const sorted = [...posts].sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt));
        if (sorted.length === 0) {
            recentPostsList.innerHTML = '<div class="post-placeholder"><p>No posts yet.</p></div>';
            return;
        }
        let html = '';
        sorted.slice(0, 5).forEach(post => {
            html += `<div class="post-list-item" data-post-id="${post.id}">
                <div class="post-list-image">
                    <img src="${post.imageUrl}" alt="${post.title}" loading="lazy">
                    <span class="post-reading-time"><i class="far fa-clock"></i> ${calcReadingTime(post.content || '')}</span>
                </div>
                <div class="post-list-content">
                    <div class="post-category">${post.category}</div>
                    <h3 class="post-list-title">${post.title}</h3>
                    <p class="post-list-excerpt">${post.excerpt}</p>
                    <div class="post-card-meta">
                        <div class="post-author">
                            <img src="${post.author.avatar}" alt="${post.author.username}" loading="lazy">
                            <span>${post.author.username}</span>
                        </div>
                        <div class="post-stats">
                            <span><i class="far fa-heart"></i> ${post.likes}</span>
                            <span><i class="far fa-comment"></i> ${post.comments.length}</span>
                        </div>
                    </div>
                </div>
            </div>`;
        });
        recentPostsList.innerHTML = html;
        recentPostsList.querySelectorAll('.post-list-item').forEach(i => {
            i.addEventListener('click', () => showPostDetail(i.dataset.postId));
        });
    };

    const showMyPosts = () => {
        if (!myPostsSection || !myPostsList) return;
        const cu = auth.getCurrentUser();
        if (!cu) {
            if (window.showToast) window.showToast('Please log in to view your posts', 'warning');
            return;
        }
        if (!myPostsSection || !myPostsList) return;
        const up = posts.filter(p => p.author.id === cu.id);
        document.getElementById('post-detail-section').style.display = 'none';
        myPostsSection.style.display = 'block';
        if (up.length === 0) {
            myPostsList.innerHTML = '<div class="post-placeholder"><p>You have not created any posts yet.</p><button id="create-first-post" class="btn btn-primary" style="margin-top:15px;">Create Your First Post</button></div>';
            const b = document.getElementById('create-first-post');
            if (b) b.addEventListener('click', () => { createPostModal.style.display = 'flex'; });
            return;
        }
        let html = '';
        up.forEach(post => {
            html += `<div class="post-list-item" data-post-id="${post.id}">
                <div class="post-list-image"><img src="${post.imageUrl}" alt="${post.title}" loading="lazy"></div>
                <div class="post-list-content">
                    <div class="post-category">${post.category}</div>
                    <h3 class="post-list-title">${post.title}</h3>
                    <p class="post-list-excerpt">${post.excerpt}</p>
                    <div class="post-card-meta">
                        <div class="post-stats">
                            <span><i class="far fa-heart"></i> ${post.likes}</span>
                            <span><i class="far fa-comment"></i> ${post.comments.length}</span>
                            <span><i class="far fa-eye"></i> ${post.views}</span>
                        </div>
                        <div class="post-actions">
                            <button class="btn btn-outline btn-sm edit-post-btn" data-post-id="${post.id}">Edit</button>
                            <button class="btn btn-outline btn-sm delete-post-btn" data-post-id="${post.id}">Delete</button>
                        </div>
                    </div>
                </div>
            </div>`;
        });
        myPostsList.innerHTML = html;
        myPostsList.querySelectorAll('.post-list-item').forEach(i => {
            i.addEventListener('click', (e) => { if (!e.target.closest('.post-actions')) showPostDetail(i.dataset.postId); });
        });
        myPostsList.querySelectorAll('.edit-post-btn').forEach(b => {
            b.addEventListener('click', (e) => { e.stopPropagation(); editPost(b.dataset.postId); });
        });
        myPostsList.querySelectorAll('.delete-post-btn').forEach(b => {
            b.addEventListener('click', (e) => { e.stopPropagation(); deletePost(b.dataset.postId); });
        });
    };

    const showPostDetail = (postId) => {
        if (!postDetailSection || !postDetailContent) return;
        const post = posts.find(p => p.id === postId);
        if (!post) { if (window.showToast) window.showToast('Post not found', 'error'); return; }

        const pDate = new Date(post.createdAt).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });
        post.views = (post.views || 0) + 1;
        savePosts();

        document.getElementById('home-section').style.display = 'none';
        document.getElementById('featured-posts').style.display = 'none';
        document.getElementById('recent-posts').style.display = 'none';
        myPostsSection.style.display = 'none';
        document.getElementById('discover-section').style.display = 'none';
        document.getElementById('about-section').style.display = 'none';
        postDetailSection.style.display = 'block';

        postDetailContent.innerHTML = `
            <div class="post-header">
                <h1 class="post-title">${post.title}</h1>
                <div class="post-meta">
                    <div class="post-category"><i class="fas fa-tag"></i> ${post.category}</div>
                    <div class="post-date"><i class="far fa-calendar"></i> ${pDate}</div>
                    <div><i class="far fa-clock"></i> ${calcReadingTime(post.content || '')}</div>
                    <div><i class="far fa-eye"></i> ${post.views} views</div>
                </div>
                <div class="post-author-info">
                    <div class="post-author-avatar"><img src="${post.author.avatar}" alt="${post.author.username}"></div>
                    <div><div class="post-author-name">By ${post.author.username}</div></div>
                </div>
            </div>
            <div class="post-featured-image"><img src="${post.imageUrl}" alt="${post.title}"></div>
            <div class="post-content">${formatPostContent(post.content)}</div>
            <div class="post-actions-detail">
                <button class="like-post-btn" data-post-id="${post.id}"><i class="far fa-heart"></i> <span>${post.likes}</span></button>
                <button class="share-post-btn" data-post-id="${post.id}"><i class="fas fa-share"></i> Share</button>
                <div class="post-stats-detail"><span><i class="far fa-comment"></i> ${post.comments.length} comments</span></div>
            </div>
        `;

        displayComments(post);

        const likeBtn = postDetailContent.querySelector('.like-post-btn');
        if (likeBtn) {
            likeBtn.addEventListener('click', () => {
                if (!auth.isLoggedIn()) { if (window.showToast) window.showToast('Please log in to like posts', 'warning'); return; }
                post.likes++;
                likeBtn.querySelector('span').textContent = post.likes;
                likeBtn.classList.add('liked');
                savePosts();
            });
        }

        const shareBtn = postDetailContent.querySelector('.share-post-btn');
        if (shareBtn) {
            shareBtn.addEventListener('click', () => {
                if (navigator.clipboard && navigator.clipboard.writeText) {
                    navigator.clipboard.writeText(window.location.href).catch(() => {
                        fallbackCopy(window.location.href);
                    });
                } else {
                    fallbackCopy(window.location.href);
                }
                if (window.showToast) window.showToast('Link copied to clipboard!', 'success');
            });
        }
    };

    const formatPostContent = (content) => {
        return content.split('\n\n').map(p => '<p>' + p + '</p>').join('');
    };

    const displayComments = (post) => {
        if (!commentsList || !commentFormContainer) return;

        if (auth.isLoggedIn()) {
            const cu = auth.getCurrentUser();
            commentFormContainer.innerHTML = `
                <form id="comment-form">
                    <div class="comment-input-container">
                        <img src="${cu.avatar || 'assets/default-avatar.png'}" alt="avatar" class="comment-avatar">
                        <textarea id="comment-text" placeholder="Write a comment..." required></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">Post Comment</button>
                </form>`;
            const f = document.getElementById('comment-form');
            if (f) {
                f.addEventListener('submit', (e) => {
                    e.preventDefault();
                    const t = document.getElementById('comment-text').value;
                    if (t.trim()) { addComment(post.id, t); f.reset(); }
                });
            }
        } else {
            commentFormContainer.innerHTML = '<p>Please <a href="#" id="login-to-comment">log in</a> to leave a comment.</p>';
            const l = document.getElementById('login-to-comment');
            if (l) l.addEventListener('click', (e) => { e.preventDefault(); document.getElementById('login-btn').click(); });
        }

        if (post.comments.length === 0) {
            commentsList.innerHTML = '<p class="no-comments">No comments yet. Be the first to comment!</p>';
            return;
        }

        let html = '';
        [...post.comments].sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt)).forEach(c => {
            const cd = new Date(c.createdAt).toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' });
            html += `
                <div class="comment" data-comment-id="${c.id}">
                    <div class="comment-avatar"><img src="${c.author.avatar}" alt="${c.author.username}"></div>
                    <div class="comment-content">
                        <div class="comment-header">
                            <div class="comment-author">${c.author.username}</div>
                            <div class="comment-date">${cd}</div>
                        </div>
                        <div class="comment-text">${c.content}</div>
                        <div class="comment-actions">
                            <button class="like-comment-btn" data-comment-id="${c.id}"><i class="far fa-heart"></i> Like (${c.likes})</button>
                        </div>
                    </div>
                </div>`;
        });
        commentsList.innerHTML = html;
        commentsList.querySelectorAll('.like-comment-btn').forEach(b => {
            b.addEventListener('click', () => {
                if (!auth.isLoggedIn()) { if (window.showToast) window.showToast('Please log in to like comments', 'warning'); return; }
                const c = post.comments.find(x => x.id === b.dataset.commentId);
                if (c) { c.likes++; b.innerHTML = '<i class="fas fa-heart"></i> Like (' + c.likes + ')'; b.classList.add('liked'); savePosts(); }
            });
        });
    };

    const addComment = (postId, content) => {
        const post = posts.find(p => p.id === postId);
        if (!post) return;
        const cu = auth.getCurrentUser();
        if (!cu) return;
        post.comments.push({
            id: 'c' + Date.now(),
            author: { id: cu.id, username: cu.username, avatar: cu.avatar || 'assets/default-avatar.svg' },
            content: content, createdAt: new Date().toISOString(), likes: 0
        });
        savePosts();
        displayComments(post);
        if (window.showToast) window.showToast('Comment added!', 'success');
    };

    const handleCreatePost = (e) => {
        e.preventDefault();
        if (!auth.isLoggedIn()) { if (window.showToast) window.showToast('Please log in to create a post', 'warning'); return; }

        const isEditing = createPostForm.dataset.editing === 'true';
        if (isEditing) {
            const postId = createPostForm.dataset.editingId;
            const post = posts.find(p => p.id === postId);
            if (post) {
                post.title = document.getElementById('post-title').value;
                post.category = document.getElementById('post-category').value;
                post.content = document.getElementById('post-content').value;
                post.imageUrl = document.getElementById('post-image').value || post.imageUrl;
                post.excerpt = post.content.length > 150 ? post.content.substring(0, 150) + '...' : post.content;
                post.updatedAt = new Date().toISOString();
                savePosts();
                createPostModal.style.display = 'none';
                createPostForm.reset();
                const sb = createPostForm.querySelector('button[type="submit"]');
                if (sb) sb.textContent = 'Publish Post';
                delete createPostForm.dataset.editing;
                delete createPostForm.dataset.editingId;
                displayFeaturedPosts();
                displayRecentPosts();
                showMyPosts();
                if (window.showToast) window.showToast('Post updated successfully!', 'success');
            }
            return;
        }

        const title = document.getElementById('post-title').value;
        const category = document.getElementById('post-category').value;
        const content = document.getElementById('post-content').value;
        const imageUrl = document.getElementById('post-image').value || 'https://images.unsplash.com/photo-1499750310107-5fef28a66643?w=600';
        const excerpt = content.length > 150 ? content.substring(0, 150) + '...' : content;
        const cu = auth.getCurrentUser();

        posts.unshift({
            id: Date.now().toString(), title, content, excerpt, category,
            author: { id: cu.id, username: cu.username, avatar: cu.avatar || 'assets/default-avatar.svg' },
            createdAt: new Date().toISOString(), updatedAt: null, imageUrl,
            comments: [], likes: 0, views: 0, featured: false
        });
        savePosts();
        createPostModal.style.display = 'none';
        createPostForm.reset();
        displayFeaturedPosts();
        displayRecentPosts();
        showPostDetail(posts[0].id);
        if (window.showToast) window.showToast('Post published successfully!', 'success');
    };

    const editPost = (postId) => {
        const post = posts.find(p => p.id === postId);
        if (!post) return;
        document.getElementById('post-title').value = post.title;
        document.getElementById('post-category').value = post.category;
        document.getElementById('post-content').value = post.content;
        document.getElementById('post-image').value = post.imageUrl;
        const sb = createPostForm.querySelector('button[type="submit"]');
        if (sb) sb.textContent = 'Update Post';
        createPostForm.dataset.editing = 'true';
        createPostForm.dataset.editingId = postId;
        createPostModal.style.display = 'flex';
    };

    const deletePost = (postId) => {
        if (!window.confirm('Are you sure you want to delete this post?')) return;
        posts = posts.filter(p => p.id !== postId);
        savePosts();
        displayFeaturedPosts();
        displayRecentPosts();
        showMyPosts();
        if (window.showToast) window.showToast('Post deleted.', 'info');
    };

    const fallbackCopy = (text) => {
        const input = document.createElement('input');
        input.value = text;
        document.body.appendChild(input);
        input.select();
        try { document.execCommand('copy'); } catch (e) { /* ignore */ }
        input.remove();
    };

    const savePosts = () => { localStorage.setItem('blogPosts', JSON.stringify(posts)); };
    const getAllPosts = () => { return [...posts]; };
    const getPostById = (postId) => { return posts.find(p => p.id === postId); };

    return { init, showPostDetail, showMyPosts, getAllPosts, getPostById, calcReadingTime };
})();

document.addEventListener('DOMContentLoaded', () => { postsModule.init(); });
