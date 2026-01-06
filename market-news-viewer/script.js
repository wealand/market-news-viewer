document.addEventListener('DOMContentLoaded', () => {
    const indicatorsContainer = document.getElementById('indicators-container');
    const newsContainer = document.getElementById('news-container');

    const fetchAllData = async () => {
        try {
            // This single URL points to our own backend function.
            const response = await fetch('/api/get_data');
            
            if (!response.ok) {
                throw new Error(`The server responded with an error: ${response.status}`);
            }

            const data = await response.json();

            if(data.error) {
                throw new Error(data.error);
            }

            renderIndicators(data.fred);
            renderNews(data.news);

        } catch (error) {
            console.error("Error fetching data:", error);
            indicatorsContainer.innerHTML = `<div class="card loading-card">Could not load data.</div>`;
            newsContainer.innerHTML = `<div class="card loading-card">Error: ${error.message}</div>`;
        }
    };

    const renderIndicators = (fredData) => {
        indicatorsContainer.innerHTML = ''; // Clear loading message
        
        for (const key in fredData) {
            const series = fredData[key];
            const card = document.createElement('div');
            card.className = 'indicator-card';
            
            let value = parseFloat(series.value).toLocaleString();
            // Add '%' for rates
            if (key === 'CPI' || key === 'InterestRate' || key === 'Unemployment') {
                value += '%';
            }
             if (key === 'GDP'){
                value = `$${value} Trillion`;
            }


            card.innerHTML = `
                <h3>${key}</h3>
                <p class="value">${value}</p>
                <p class="date">As of ${series.date}</p>
            `;
            indicatorsContainer.appendChild(card);
        }
    };

    const renderNews = (articles) => {
        newsContainer.innerHTML = ''; // Clear loading message

        if (articles.length === 0) {
            newsContainer.innerHTML = '<div class="card loading-card">No recent news found.</div>';
            return;
        }

        articles.forEach(article => {
            const articleLink = document.createElement('a');
            articleLink.className = 'news-article';
            articleLink.href = article.url;
            articleLink.target = '_blank';
            articleLink.rel = 'noopener noreferrer';

            articleLink.innerHTML = `
                <h3>${article.title}</h3>
                <p>Source: ${article.source.name}</p>
            `;
            newsContainer.appendChild(articleLink);
        });
    };

    fetchAllData();
});
