import { useState } from 'react';
import { FiFilter, FiChevronDown } from 'react-icons/fi';
import reactLogo from './assets/react.svg';
import viteLogo from '/vite.svg';
import './App.css';
import HomePageButton from './components/HomePageButton/HomePageButton.jsx';
import Button from './components/Button/Button';
import Navbar from './components/Navbar/Navbar';
import SearchBar from './components/SearchBar/SearchBar';
import AnimeCard from './components/AnimeCard/AnimeCard';
import AnimeGrid from './components/AnimeGrid/AnimeGrid';
import Sidebar from './components/Sidebar/Sidebar';
import MainContent from './components/MainContent/MainContent';
import Modal from './components/Modal/Modal';
import RatingStars from './components/RatingStars/RatingStars';
import Tabs from './components/Tabs/Tabs';
import Dropdown from './components/Dropdown/Dropdown';
import AnimeList from './components/AnimeList/AnimeList';
import RatingModal from './components/RatingModal/RatingModal';

const mockAnime = [
    {
        variant: "grid",
        title: "Attack on Titan",
        image: "https://avatars.mds.yandex.net/get-kinopoisk-image/1704946/9d6bd914-23a5-4c47-96cb-34eb86e5e6f8/1920x",
        score: 9.1,
        genres: ["Action", "Drama"]
    },
    {
        variant: "grid",
        title: "The promised neverland",
        image: "https://i.pinimg.com/550x/99/cf/fe/99cffe494ca32c988e121b04bc381e76.jpg",
        score: 8.6,
        genres: ["Action", "Drama"]
    },
];

const listAnime = {
    watched: [
        {
            variant: "list",
            title: "Attack on Titan",
            image: "https://avatars.mds.yandex.net/get-kinopoisk-image/1704946/9d6bd914-23a5-4c47-96cb-34eb86e5e6f8/1920x",
            score: 9.1,
            genres: ["Action", "Drama"]
        },
        {
            variant: "list",
            title: "The promised neverland",
            image: "https://i.pinimg.com/550x/99/cf/fe/99cffe494ca32c988e121b04bc381e76.jpg",
            score: 8.6,
            genres: ["Action", "Drama"]
        },
    ],
    watching: [
        {
            variant: "list",
            title: "Attack on Titan",
            image: "https://avatars.mds.yandex.net/get-kinopoisk-image/1704946/9d6bd914-23a5-4c47-96cb-34eb86e5e6f8/1920x",
            score: 9.1,
            genres: ["Action", "Drama"]
        },
        {
            variant: "list",
            title: "The promised neverland",
            image: "https://i.pinimg.com/550x/99/cf/fe/99cffe494ca32c988e121b04bc381e76.jpg",
            score: 8.6,
            genres: ["Action", "Drama"]
        },
    ],
    planed: [
        {
            variant: "list",
            title: "Attack on Titan",
            image: "https://avatars.mds.yandex.net/get-kinopoisk-image/1704946/9d6bd914-23a5-4c47-96cb-34eb86e5e6f8/1920x",
            score: 9.1,
            genres: ["Action", "Drama"]
        },
        {
            variant: "list",
            title: "The promised neverland",
            image: "https://i.pinimg.com/550x/99/cf/fe/99cffe494ca32c988e121b04bc381e76.jpg",
            score: 8.6,
            genres: ["Action", "Drama"]
        },
    ],
    dropped: [
        {
            variant: "list",
            title: "Attack on Titan",
            image: "https://avatars.mds.yandex.net/get-kinopoisk-image/1704946/9d6bd914-23a5-4c47-96cb-34eb86e5e6f8/1920x",
            score: 9.1,
            genres: ["Action", "Drama"]
        },
        {
            variant: "list",
            title: "The promised neverland",
            image: "https://i.pinimg.com/550x/99/cf/fe/99cffe494ca32c988e121b04bc381e76.jpg",
            score: 8.6,
            genres: ["Action", "Drama"]
        },
    ]
};

function App() {

  const [count, setCount] = useState(0)
    const [isModalOpen, setIsModalOpen] = useState(false);
    const [userRating, setUserRating] = useState(0);

    const tabs = [
        {
            label: "Просмотрено (12)",
            content: <AnimeList animeList={listAnime.watched} />
        },
        {
            label: "Смотрю (8)",
            content: <AnimeList animeList={listAnime.watching} />
        },
        {
            label: "В планах (5)",
            content: <AnimeList animeList={listAnime.planed} />
        },
        {
            label: "Брошено (3)",
            content: <AnimeList animeList={listAnime.dropped} />
        }
    ];

    const [genre, setGenre] = useState('Все жанры');
    const [year, setYear] = useState('Все годы');

  return (
    <>
      <div style={{ background: '#1a1a1a', minHeight: '100dvh' }}>
          <Navbar />
          <main style={{ padding: '20px' }}>
              <SearchBar />
              <Button color="pink" onClick={() => alert('ты зайка!')}>
                  Button
              </Button>
          </main>
          <div style={{ display: 'flex', gap: '20px' }}>
              <Sidebar>
                  <h3>Filters</h3>
                  <Dropdown
                      trigger={
                          <Button color="yellow">
                              Жанр: {genre} <FiChevronDown />
                          </Button>
                      }
                  >
                      <button onClick={() => setGenre('Все жанры')}>Все жанры</button>
                      <button onClick={() => setGenre('Сёнэн')}>Сёнэн</button>
                      <button onClick={() => setGenre('Романтика')}>Романтика</button>
                  </Dropdown>

                  <Dropdown
                      trigger={
                          <Button color="yellow">
                              Год: {year} <FiChevronDown />
                          </Button>
                      }
                  >
                      <button onClick={() => setYear('Все годы')}>Все годы</button>
                      <button onClick={() => setYear('2020-2023')}>2020-2023</button>
                      <button onClick={() => setYear('2010-2019')}>2010-2019</button>
                  </Dropdown>
              </Sidebar>

              <MainContent>
                  <h1>Top Anime</h1>
                  <AnimeGrid>
                      {mockAnime.map((anime, index) => (
                          <AnimeCard key={index} {...anime} />
                      ))}
                  </AnimeGrid>
              </MainContent>
          </div>
          <div>
              <Button color="pink" onClick={() => setIsModalOpen(true)}>Оценить аниме</Button>

              <RatingModal isOpen={isModalOpen} onClose={() => setIsModalOpen(false)}>
              </RatingModal>
          </div>
          <div>
              <Tabs tabs={tabs} />
          </div>
      </div>

      <div>
        <HomePageButton color="pink" onClick={() => alert('Clicked!')}>
            Button
        </HomePageButton>
        <Button color="pink" onClick={() => alert('Clicked!')}>
            Button
        </Button>
      </div>
    </>
  )
}

export default App
