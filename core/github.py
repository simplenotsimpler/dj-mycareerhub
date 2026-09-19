import logging

import requests
from decouple import config

# Set up logger
logger = logging.getLogger(__name__)



def get_projects():
    """
    Fetch pinned repositories from GitHub GraphQL API.

    Returns:
        list[dict]: Flattened, repositories in order pinned in GitHub.
    """
    token = config('GH_TOKEN', default=None)
    url = config('GH_URL', default=None)

    # JSON API Response like dictionary
    # only need a message if failure. if success will just show projects.
    projects = {
        'success': False,
        'message': 'Oops, unable to fetch projects from GitHub. Check logs for details.',
        'data': []
    }

    if not token or not url:
        # raise RuntimeError(
        #     "Missing GH_TOKEN or GH_URL in environment variables (.env).")
        logger.error(
            'Missing GH_TOKEN or GH_URL in environment variables (.env).')
        return projects

    gh_query = {
        'query': """
        query {
          viewer {
            pinnedItems(first: 10) {
              repos: nodes {
                ... on Repository {
                  name
                  description
                  url
                  homepageUrl
                  openGraphImageUrl
                  stargazerCount
                  createdAt
                  updatedAt
                  pushedAt
                  forks { totalCount }
                  watchers { totalCount }
                  topics: repositoryTopics(first: 20) {
                    nodes { topic { name } }
                  }
                  languages(first: 20, orderBy: {field: SIZE, direction: DESC}) {
                    edges { node { name } }
                  }
                }
              }
            }
          }
        }
        """
    }

    headers = {
        'Content-Type': 'application/json; charset=UTF-8',
        'Authorization': f'Bearer {token}',
    }

    try:
        response = requests.post(
            url, json=gh_query, headers=headers, timeout=3)
        response.raise_for_status()
    except requests.RequestException as e:
        # raise RuntimeError(f"GitHub API request failed: {e}")
        logger.error(f'GitHub API request failed: {e}')
        return projects

    try:
        repos = response.json()['data']['viewer']['pinnedItems']['repos']
    except (KeyError, TypeError) as e:
        # raise RuntimeError(f"Unexpected GitHub API response: {e}")
        logger.error(f'Unexpected GitHub API response: {e}')
        # projects["success"] = False
        return projects

    # Because this is list, retains order pinned on GitHub profile

    repos_with_flat = []
    for repo in repos:
        repo['topics'] = [n['topic']['name']
                          for n in repo['topics']['nodes']]
        repo['languages'] = [e['node']['name']
                             for e in repo['languages']['edges']]
        repos_with_flat.append(repo)

    # Adjust Brickyard repo manually
    # still need date in case display date on portfolio
    for repo in repos_with_flat:
        if repo['name'] == 'brickyard-ceramics':
            repo['createdAt'] = '2020-06-15'
            repo['pushedAt'] = '2021-10-08'
            repo['languages'] = ['HTML', 'CSS']

    projects = {'success': True,
                'message': 'Successfully retrieved projects', 'data': repos_with_flat}

    return projects
