from asyncpg import Pool

from src.schemas.heakthcheck import AcceptanceFbsActNewDate

class CheckerRepository:
    def __init__(self, db: Pool):
        self.db = db

    async def check_outer_tables(self):
        query = """
        SELECT * from acceptance_fbs_acts_new afan
        WHERE afan.date = CURRENT_DATE
        LIMIT 1;
        """

        result = await self.db.fetchrow(query=query)
        print(result, type(result))
        return result


