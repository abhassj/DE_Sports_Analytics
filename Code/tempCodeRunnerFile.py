def get_top_scorer(match_id):
    match_batting = batting_summary[batting_summary['match_id'] == match_id]
    if not match_batting.empty:
        top_scorer = match_batting.loc[match_batting['runs'].idxmax()]
        return {
            "batsmanName": top_scorer['batsmanName'],
            "team": top_scorer['teamInnings'],
            "runs": top_scorer['runs'],
            "balls": top_scorer['balls'],
            "strikeRate": top_scorer['SR']
        }
    return "Match ID not found in batting data."