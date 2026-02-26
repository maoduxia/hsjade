/**
 * 红山玉器鉴定系统 - 前端应用
 */

// API 配置
const API_BASE_URL = 'http://localhost:8000/api/v1';

// 路由
const routes = {
    home: () => renderHome(),
    identify: () => renderIdentify(),
    artifacts: () => renderArtifacts(),
    artifact: (id) => renderArtifactDetail(id),
    about: () => renderAbout()
};

// 当前页面
let currentPage = 'home';

// 初始化
function init() {
    renderLayout();
    navigate('home');
}

// 渲染布局
function renderLayout() {
    const app = document.getElementById('app');
    app.innerHTML = `
        <header>
            <h1>🏺 红山玉器鉴定</h1>
            <p>AI 辅助鉴定系统 · 传承五千年文明</p>
        </header>
        <nav>
            <ul>
                <li><a href="#home" data-page="home" class="nav-link">首页</a></li>
                <li><a href="#identify" data-page="identify" class="nav-link">上传鉴定</a></li>
                <li><a href="#artifacts" data-page="artifacts" class="nav-link">器物库</a></li>
                <li><a href="#about" data-page="about" class="nav-link">关于</a></li>
            </ul>
        </nav>
        <main class="container" id="main-content"></main>
    `;
    
    // 绑定导航事件
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const page = link.dataset.page;
            navigate(page);
        });
    });
}

// 导航
function navigate(page, params = null) {
    currentPage = page;
    
    // 更新导航状态
    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.toggle('active', link.dataset.page === page);
    });
    
    // 渲染页面
    const main = document.getElementById('main-content');
    main.innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    
    if (routes[page]) {
        setTimeout(() => {
            main.innerHTML = routes[page](params);
            bindPageEvents(page);
        }, 100);
    }
}

// 绑定页面事件
function bindPageEvents(page) {
    if (page === 'identify') {
        bindIdentifyEvents();
    } else if (page === 'artifacts') {
        bindArtifactsEvents();
    }
}

// ==================== 首页 ====================
function renderHome() {
    return `
        <div class="card">
            <h2 class="card-title">欢迎使用红山玉器鉴定系统</h2>
            <p style="margin-bottom: 20px;">
                本系统基于 AI 技术和红山玉器专家知识库，帮助您初步鉴定玉器是否为红山文化真品。
            </p>
            <div style="display: flex; gap: 16px; flex-wrap: wrap;">
                <button class="btn btn-primary" onclick="navigate('identify')">
                    🔍 开始鉴定
                </button>
                <button class="btn" onclick="navigate('artifacts')" style="background: white; border: 1px solid var(--border);">
                    📚 浏览器物库
                </button>
            </div>
        </div>
        
        <div class="card">
            <h2 class="card-title">鉴定流程</h2>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px;">
                <div style="text-align: center; padding: 20px;">
                    <div style="font-size: 48px; margin-bottom: 16px;">📸</div>
                    <h3>1. 上传图片</h3>
                    <p style="color: var(--text-light);">上传玉器的多角度高清图片</p>
                </div>
                <div style="text-align: center; padding: 20px;">
                    <div style="font-size: 48px; margin-bottom: 16px;">🤖</div>
                    <h3>2. AI 分析</h3>
                    <p style="color: var(--text-light);">AI 分析造型、工艺、皮壳特征</p>
                </div>
                <div style="text-align: center; padding: 20px;">
                    <div style="font-size: 48px; margin-bottom: 16px;">📊</div>
                    <h3>3. 获取报告</h3>
                    <p style="color: var(--text-light);">查看鉴定结果和专家建议</p>
                </div>
            </div>
        </div>
        
        <div class="card">
            <h2 class="card-title">注意事项</h2>
            <ul class="list">
                <li class="list-item">
                    <span class="list-icon">⚠️</span>
                    <span>本系统仅供参考，最终鉴定请以专家上手鉴定为准</span>
                </li>
                <li class="list-item">
                    <span class="list-icon">📷</span>
                    <span>建议上传整体图、细节图、孔道图等多角度照片</span>
                </li>
                <li class="list-item">
                    <span class="list-icon">🔍</span>
                    <span>红山玉器鉴定需要综合造型、工艺、皮壳等多维度判断</span>
                </li>
            </ul>
        </div>
    `;
}

// ==================== 上传鉴定 ====================
function renderIdentify() {
    return `
        <div class="card">
            <h2 class="card-title">上传玉器图片</h2>
            <div class="upload-zone" id="upload-zone">
                <div class="upload-icon">📤</div>
                <div class="upload-text">点击或拖拽上传图片</div>
                <div class="upload-hint">支持 JPG、PNG 格式，最多 10 张</div>
                <input type="file" id="file-input" multiple accept="image/*" style="display: none;">
            </div>
            <div class="image-preview" id="image-preview"></div>
        </div>
        
        <div class="card">
            <h2 class="card-title">补充信息</h2>
            <div class="form-group">
                <label class="form-label">器物描述</label>
                <textarea class="form-textarea" id="description" placeholder="请描述器物的来源、尺寸、重量等基本信息..."></textarea>
            </div>
            <div class="form-group">
                <label class="form-label">您的疑问</label>
                <textarea class="form-textarea" id="user-notes" placeholder="您希望专家重点关注哪些方面？"></textarea>
            </div>
            <button class="btn btn-primary" id="submit-btn" onclick="submitIdentification()">
                开始鉴定
            </button>
        </div>
        
        <div id="result-container"></div>
    `;
}

// 绑定鉴定页面事件
function bindIdentifyEvents() {
    const uploadZone = document.getElementById('upload-zone');
    const fileInput = document.getElementById('file-input');
    const previewContainer = document.getElementById('image-preview');
    
    let selectedFiles = [];
    
    // 点击上传
    uploadZone.addEventListener('click', () => fileInput.click());
    
    // 文件选择
    fileInput.addEventListener('change', (e) => {
        handleFiles(e.target.files);
    });
    
    // 拖拽上传
    uploadZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadZone.classList.add('dragover');
    });
    
    uploadZone.addEventListener('dragleave', () => {
        uploadZone.classList.remove('dragover');
    });
    
    uploadZone.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadZone.classList.remove('dragover');
        handleFiles(e.dataTransfer.files);
    });
    
    // 处理文件
    function handleFiles(files) {
        Array.from(files).forEach(file => {
            if (!file.type.startsWith('image/')) return;
            if (selectedFiles.length >= 10) return;
            
            selectedFiles.push(file);
            
            const reader = new FileReader();
            reader.onload = (e) => {
                const div = document.createElement('div');
                div.className = 'preview-item';
                div.innerHTML = `
                    <img src="${e.target.result}" alt="preview">
                    <button class="preview-remove" onclick="this.parentElement.remove()">×</button>
                `;
                previewContainer.appendChild(div);
            };
            reader.readAsDataURL(file);
        });
    }
    
    // 保存到全局
    window.selectedFiles = selectedFiles;
}

// 提交鉴定
async function submitIdentification() {
    const btn = document.getElementById('submit-btn');
    const container = document.getElementById('result-container');
    
    btn.disabled = true;
    btn.textContent = '分析中...';
    
    // 模拟 API 调用
    setTimeout(() => {
        container.innerHTML = renderResult({
            is_hongshan_style: true,
            style_confidence: 0.75,
            authenticity_assessment: 'suspicious',
            overall_confidence: 0.65,
            shape_score: 7.5,
            craftsmanship_score: 6.0,
            patina_score: 5.5,
            key_findings: [
                '造型符合红山玉龙特征，C形轮廓线条流畅',
                '比例协调，长吻、梭形眼、鬃毛上扬'
            ],
            red_flags: [
                '钻孔螺旋痕过于规整，疑似电动工具',
                '包浆均匀度偏高，缺乏自然老化特征',
                '表面光泽略显浮光，不够深入'
            ],
            recommendation: '造型符合红山风格，但工艺痕迹存在疑点。建议：1) 寻求专家上手鉴定；2) 提供更多微距图片；3) 了解器物来源。'
        });
        
        btn.disabled = false;
        btn.textContent = '开始鉴定';
    }, 2000);
}

// 渲染鉴定结果
function renderResult(result) {
    const assessmentLabels = {
        'likely_authentic': { text: '可能真品', class: 'badge-success' },
        'suspicious': { text: '存疑', class: 'badge-warning' },
        'likely_fake': { text: '可能仿品', class: 'badge-danger' },
        'uncertain': { text: '不确定', class: 'badge-warning' }
    };
    
    const badge = assessmentLabels[result.authenticity_assessment] || assessmentLabels.uncertain;
    
    return `
        <div class="card result-section">
            <div class="result-header">
                <h2 class="card-title" style="margin: 0; border: none;">鉴定结果</h2>
                <span class="result-badge ${badge.class}">${badge.text}</span>
            </div>
            
            <div style="margin-bottom: 24px;">
                <div class="score-bar">
                    <div class="score-header">
                        <span class="score-label">造型符合度</span>
                        <span class="score-value">${result.shape_score}/10</span>
                    </div>
                    <div class="score-progress">
                        <div class="score-fill ${result.shape_score >= 7 ? 'high' : result.shape_score >= 5 ? 'medium' : 'low'}" style="width: ${result.shape_score * 10}%"></div>
                    </div>
                </div>
                
                <div class="score-bar">
                    <div class="score-header">
                        <span class="score-label">工艺水平</span>
                        <span class="score-value">${result.craftsmanship_score}/10</span>
                    </div>
                    <div class="score-progress">
                        <div class="score-fill ${result.craftsmanship_score >= 7 ? 'high' : result.craftsmanship_score >= 5 ? 'medium' : 'low'}" style="width: ${result.craftsmanship_score * 10}%"></div>
                    </div>
                </div>
                
                <div class="score-bar">
                    <div class="score-header">
                        <span class="score-label">皮壳包浆</span>
                        <span class="score-value">${result.patina_score}/10</span>
                    </div>
                    <div class="score-progress">
                        <div class="score-fill ${result.patina_score >= 7 ? 'high' : result.patina_score >= 5 ? 'medium' : 'low'}" style="width: ${result.patina_score * 10}%"></div>
                    </div>
                </div>
            </div>
            
            <div style="margin-bottom: 24px;">
                <h3 style="margin-bottom: 12px; color: var(--primary);">关键发现</h3>
                <ul class="list">
                    ${result.key_findings.map(f => `
                        <li class="list-item">
                            <span class="list-icon">✓</span>
                            <span>${f}</span>
                        </li>
                    `).join('')}
                </ul>
            </div>
            
            <div style="margin-bottom: 24px;">
                <h3 style="margin-bottom: 12px; color: var(--danger);">疑点标注</h3>
                <ul class="list">
                    ${result.red_flags.map(f => `
                        <li class="list-item">
                            <span class="list-icon">⚠️</span>
                            <span>${f}</span>
                        </li>
                    `).join('')}
                </ul>
            </div>
            
            <div style="background: var(--bg); padding: 16px; border-radius: 8px;">
                <h3 style="margin-bottom: 12px; color: var(--primary);">专家建议</h3>
                <p>${result.recommendation}</p>
            </div>
        </div>
    `;
}

// ==================== 器物库 ====================
async function renderArtifacts() {
    // 模拟数据
    const artifacts = [
        { id: 1, name: 'C形玉龙', category: 'c_dragon', location: '中国国家博物馆', status: 'confirmed' },
        { id: 2, name: '玉猪龙', category: 'pig_dragon', location: '辽宁省博物馆', status: 'confirmed' },
        { id: 3, name: '勾云形玉器', category: 'cloud_hook', location: '辽宁省博物馆', status: 'confirmed' }
    ];
    
    return `
        <div class="card">
            <h2 class="card-title">博物馆藏品</h2>
            <div class="artifact-grid">
                ${artifacts.map(a => `
                    <div class="artifact-card" onclick="navigate('artifact', ${a.id})">
                        <div class="artifact-image" style="background: linear-gradient(135deg, #8B4513 0%, #D2691E 100%); display: flex; align-items: center; justify-content: center; color: white; font-size: 48px;">
                            🏺
                        </div>
                        <div class="artifact-info">
                            <div class="artifact-name">${a.name}</div>
                            <div class="artifact-meta">${a.location}</div>
                            <span class="artifact-status status-confirmed">博物馆确认</span>
                        </div>
                    </div>
                `).join('')}
            </div>
        </div>
    `;
}

function bindArtifactsEvents() {
    // 可以添加筛选、搜索等功能
}

function renderArtifactDetail(id) {
    return `
        <div class="card">
            <h2 class="card-title">器物详情</h2>
            <p>ID: ${id}</p>
            <button class="btn" onclick="navigate('artifacts')" style="background: white; border: 1px solid var(--border);">
                ← 返回列表
            </button>
        </div>
    `;
}

// ==================== 关于 ====================
function renderAbout() {
    return `
        <div class="card">
            <h2 class="card-title">关于红山文化</h2>
            <p style="margin-bottom: 16px;">
                红山文化（约公元前4700年—前2900年）是发源于中国东北地区的新石器时代文化，
                因1935年发现于内蒙古赤峰市红山而得名。
            </p>
            <p style="margin-bottom: 16px;">
                红山玉器是红山文化的重要组成部分，以C形龙、玉猪龙、勾云形器等为代表，
                具有独特的造型风格和精湛的工艺水平，被誉为"中华第一龙"。
            </p>
        </div>
        
        <div class="card">
            <h2 class="card-title">关于本系统</h2>
            <p>
                本系统结合 AI 技术和专家知识库，旨在帮助收藏爱好者初步了解红山玉器的鉴定要点。
                但玉器鉴定是一门复杂的学问，最终判断仍需依赖专家上手鉴定。
            </p>
        </div>
    `;
}

// 启动
init();
