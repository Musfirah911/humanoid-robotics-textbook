import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
// import HomepageFeatures from '@site/src/components/HomepageFeatures'; // Removed this import
import Heading from '@theme/Heading';

import styles from './index.module.css';

import ChatbotBrowserOnly from '@site/src/components/ChatKit';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">
          {siteConfig.title}
        </Heading>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={clsx('hero__text', styles.homepageDescription)}>
          <p>
            This comprehensive textbook provides a deep dive into the interdisciplinary field of Physical AI & Humanoid Robotics.
            It covers fundamental concepts, cutting-edge research, and practical applications, bridging the gap between theoretical knowledge and real-world robotic systems.
          </p>
          <p>
            <strong>Intended Audience:</strong> Students, researchers, and engineers in robotics, artificial intelligence, computer science, and mechanical engineering.
          </p>
        </div>
        <div className={styles.buttons}>
          <Link
            className="button button--secondary button--lg"
            to="/docs/intro">
            Start Reading 📖
          </Link>
        </div>
      </div>
    </header>
  );
}

export default function Home(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={`Welcome to ${siteConfig.title}`}
      description="An open-source textbook on Physical AI & Humanoid Robotics">
      <HomepageHeader />
      <main>
        <div className="container" style={{padding: '2rem 0'}}>
          <ChatbotBrowserOnly />
        </div>
      </main>
    </Layout>
  );
}
